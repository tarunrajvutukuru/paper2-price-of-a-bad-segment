#!/usr/bin/env python3
"""Acceptance item 5, second half: generated v2 field fidelity against the Synthea source, every patient (no sampling).
Checks PID-7 (DOB), PID-8 (sex); per ADT: PV1-44/45 vs Encounter.period and the DG1-3 code set vs Conditions of that encounter;
per PPR: PRB-3 code and PRB-16 onset vs the Condition; per ORU: OBX-5 systolic/diastolic vs the panel components.
Timestamps are compared as local wall clock without offset (the clean-arm convention). Expectation: 0 mismatches.
Usage: python3 scripts/check_fields.py SRC_DIR V2_ARM_DIR"""
import json, sys, glob, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from gen_v2 import local_ts, ref_id
src, v2 = sys.argv[1], sys.argv[2]
src_index = {}
for fp in glob.glob(os.path.join(src, "*.json")):
    for part in os.path.basename(fp)[:-5].split("_"):
        if len(part) == 36: src_index[part] = fp
C = collections.Counter(); bad = []
def segs(fp): return [l for l in open(fp, newline="").read().split("\r") if l]
def fld(seg, i):
    f = seg.split("|"); return f[i] if i < len(f) else ""
for pdir in sorted(glob.glob(os.path.join(v2, "*/"))):
    mrn = os.path.basename(pdir.rstrip("/")); sfp = src_index.get(mrn)
    if not sfp: bad.append((mrn, "no source")); continue
    pat = None; enc = {}; conds = []; panels = {}
    for e in json.load(open(sfp)).get("entry", []):
        r = e["resource"]; t = r["resourceType"]
        if t == "Patient": pat = r
        elif t == "Encounter": enc[r["id"]] = r
        elif t == "Condition": conds.append(r)
        elif t == "Observation" and (r.get("code", {}).get("coding") or [{}])[0].get("code") == "85354-9":
            comp = {(c.get("code", {}).get("coding") or [{}])[0].get("code"): c.get("valueQuantity", {}).get("value") for c in r.get("component", [])}
            panels[local_ts(r.get("effectiveDateTime"))] = comp
    by_enc = collections.defaultdict(set)
    for c in conds: by_enc[ref_id(c.get("encounter"))].add((c.get("code", {}).get("coding") or [{}])[0].get("code"))
    by_id = {c["id"]: c for c in conds}
    for f in sorted(glob.glob(os.path.join(pdir, "*.hl7"))):
        S = segs(f); kind = os.path.basename(f).split("_")[1]
        pid = next((s for s in S if s.startswith("PID|")), "")
        C["pid7"] += 1
        if fld(pid, 7) != local_ts(pat.get("birthDate"), True): C["pid7_bad"] += 1; bad.append((mrn, f, "PID-7", fld(pid, 7), pat.get("birthDate")))
        C["pid8"] += 1
        if fld(pid, 8) != {"male": "M", "female": "F"}.get(pat.get("gender"), "O"): C["pid8_bad"] += 1; bad.append((mrn, f, "PID-8", fld(pid, 8), pat.get("gender")))
        if kind == "adt":
            pv1 = next((s for s in S if s.startswith("PV1|")), ""); vis = fld(pv1, 19).split("^")[0]; e = enc.get(vis)
            C["adt"] += 1
            if not e: C["adt_bad"] += 1; bad.append((mrn, f, "PV1-19 not a source encounter", vis)); continue
            per = e.get("period", {})
            if fld(pv1, 44) != local_ts(per.get("start")) or fld(pv1, 45) != local_ts(per.get("end")):
                C["adt_bad"] += 1; bad.append((mrn, f, "PV1-44/45", fld(pv1, 44), fld(pv1, 45), per))
            got = {fld(s, 3).split("^")[0] for s in S if s.startswith("DG1|")}
            if got != by_enc.get(vis, set()): C["adt_bad"] += 1; bad.append((mrn, f, "DG1 set", sorted(got), sorted(by_enc.get(vis, set()))))
        elif kind == "ppr":
            prb = next((s for s in S if s.startswith("PRB|")), ""); cid = fld(prb, 4); c = by_id.get(cid)
            C["ppr"] += 1
            if not c: C["ppr_bad"] += 1; bad.append((mrn, f, "PRB-4 not a source condition", cid)); continue
            if fld(prb, 3).split("^")[0] != (c.get("code", {}).get("coding") or [{}])[0].get("code") or fld(prb, 16) != local_ts(c.get("onsetDateTime")):
                C["ppr_bad"] += 1; bad.append((mrn, f, "PRB-3/16", fld(prb, 3), fld(prb, 16), c.get("onsetDateTime")))
        elif kind == "oru":
            obx = [s for s in S if s.startswith("OBX|")]; C["oru"] += 1
            vals = {fld(s, 3).split("^")[0]: fld(s, 5) for s in obx}; ts = {fld(s, 14) for s in obx}
            if len(ts) != 1: C["oru_bad"] += 1; bad.append((mrn, f, "OBX-14 differs within panel", ts)); continue
            p = panels.get(next(iter(ts)))
            if not p: C["oru_bad"] += 1; bad.append((mrn, f, "OBX-14 not a source panel time", ts)); continue
            if any(float(vals.get(k, "nan")) != float(p.get(k)) for k in ("8480-6", "8462-4")):
                C["oru_bad"] += 1; bad.append((mrn, f, "OBX-5 values", vals, p))
for k in ("pid7", "pid8", "adt", "ppr", "oru"):
    print(f"{k}: checked {C[k]}, mismatched {C[k+'_bad']}")
print("RESULT:", "PASS" if not bad else f"FAIL ({len(bad)})")
for b in bad[:10]: print("  ", b)
