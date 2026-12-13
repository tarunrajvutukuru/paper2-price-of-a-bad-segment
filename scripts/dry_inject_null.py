#!/usr/bin/env python3
"""Gate 3 (step 3 decision, 2026-12-08): dry injection of the null-value defect on Synthea-direct FHIR, no v2 involved.
For a fraction SEVERITY of blood-pressure panels (85354-9), chosen at random with SEED, remove valueQuantity from both components
(the FHIR-side image of OBX-5 null; one ORU carries one panel, so the panel fraction equals the message fraction). Everything else is
untouched. Writes the modified bundles to OUT_DIR and a manifest results/raw/dry_null_<label>.json with: panels total, panels nulled,
patients exposed (at least one nulled panel), patients whose most recent in-period BP day was nulled.
Generalised 2026-12-12 for CMS122: --code 4548-4 nulls the HbA1c result (valueQuantity on the resource itself; one ORU carries one
result, so the result fraction equals the message fraction). Default --code 85354-9 keeps the gate 3 behaviour exactly.
Usage: python3 scripts/dry_inject_null.py SRC_DIR OUT_DIR SEVERITY SEED LABEL [--only-ids FILE] [--code 85354-9] [--start 2026-01-01 --end 2026-12-31]"""
import json, sys, glob, os, random
a = sys.argv; src, out, sev, seed, label = a[1], a[2], float(a[3]), int(a[4]), a[5]
only = set(l.strip() for l in open(a[a.index("--only-ids") + 1])) if "--only-ids" in a else None
start = a[a.index("--start") + 1] if "--start" in a else "2026-01-01"; end = a[a.index("--end") + 1] if "--end" in a else "2026-12-31"
CODE = a[a.index("--code") + 1] if "--code" in a else "85354-9"
os.makedirs(out, exist_ok=True); rng = random.Random(seed)
files = sorted(glob.glob(os.path.join(src, "*.json")))
if only: files = [f for f in files if any(i in os.path.basename(f) for i in only)]
# pass 1: enumerate panels in a fixed order so the draw is reproducible
panels = []
for fp in files:
    b = json.load(open(fp))
    for e in b.get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "Observation" and (r.get("code", {}).get("coding") or [{}])[0].get("code") == CODE:
            panels.append((fp, r["id"], r.get("effectiveDateTime", "")))
k = round(sev * len(panels)); chosen = set((fp, rid) for fp, rid, _ in rng.sample(panels, k))
exposed = set(); last_day_hit = set(); n_pat = 0
for fp in files:
    b = json.load(open(fp)); pat = None; inperiod = []
    for e in b.get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "Patient": pat = r["id"]
        if r["resourceType"] == "Observation" and (r.get("code", {}).get("coding") or [{}])[0].get("code") == CODE:
            t = r.get("effectiveDateTime", "")
            if start <= t[:10] <= end: inperiod.append((t[:10], r["id"]))
            if (fp, r["id"]) in chosen:
                for c in r.get("component", []): c.pop("valueQuantity", None)
                r.pop("valueQuantity", None)
                exposed.add(pat)
    if inperiod:
        last = max(d for d, _ in inperiod)
        if any((fp, rid) in chosen for d, rid in inperiod if d == last): last_day_hit.add(pat)
    n_pat += 1
    json.dump(b, open(os.path.join(out, os.path.basename(fp)), "w"))
man = {"label": label, "code": CODE, "severity": sev, "seed": seed, "patients": n_pat, "panels": len(panels), "panels_nulled": k,
       "patients_exposed": len(exposed), "patients_last_day_nulled": len(last_day_hit),
       "exposed_ids": sorted(exposed), "last_day_nulled_ids": sorted(last_day_hit)}
os.makedirs("results/raw", exist_ok=True); json.dump(man, open(f"results/raw/dry_null_{label}.json", "w"), indent=1); print(json.dumps(man))
