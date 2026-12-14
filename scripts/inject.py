#!/usr/bin/env python3
"""Defect injector (stage 5), implemented to protocol/injector-spec.md (2026-12-13). Reads ONLY the clean message stream and the seed.
Classes: NV null value (OBX-5 emptied, per ORU message); CS code-system swap (OBX-3.3 and OBR-4.3 LN -> LNC, per ORU message);
TZa wrong explicit offset (-0800 appended to OBX-14, PV1-44, PV1-45, EVN-2, per message); TZb receiver zone (graded: no edit; sampled messages are converted under the wrong zone, listed in zone_wrong.txt);
DOB missing date of birth (PID-7 emptied, per patient); MRG wrongful merge (pairs of patients, A40 after both first messages, absorbed patient's
messages moved into the survivor's folder); SPL unmerged duplicate (PID-3 -> <MRN>-2 on every message after a random cut date, per patient);
NEG negative control (PID-5 patient name replaced by a fixed placeholder, per patient; PID-11 is absent from the generated stream, 2026-12-13); NONE severity-0 path.
Eligible units: ORU messages with a measure-read OBX (8480-6, 8462-4, 4548-4) dated in the year (NV, CS); messages with any in-year DTM field
(TZa); patients with at least one in-year message (DOB, MRG, SPL, NEG). Severity = fraction of eligible units; k = round(sev * n).
Output: OUT/<folder>/*.hl7 for TOUCHED folders only (every message of a touched folder is written, edited or not), manifest CSV
(file, op, segment, field, before, after, class, seed) and run JSON (counts, touched folders, zone). Inversion: scripts/invert_injection.py.
Usage: python3 scripts/inject.py --src SRC_ARM_DIR --out OUT_DIR --cls NV|CS|TZa|TZb|DOB|MRG|SPL|NEG|NONE --severity 0.05 --seed 1 [--year 2026]"""
import argparse, csv, glob, json, os, random, re, sys
ap = argparse.ArgumentParser(); ap.add_argument("--src", required=True); ap.add_argument("--out", required=True); ap.add_argument("--cls", required=True)
ap.add_argument("--severity", type=float, required=True); ap.add_argument("--seed", type=int, required=True); ap.add_argument("--year", type=int, default=2026)
a = ap.parse_args(); Y = str(a.year); CODES = {"8480-6", "8462-4", "4548-4"}
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s):
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, "w", encoding="utf-8", newline="").write(s)
def segs(s): return [p for p in re.split(r"\r\n|\r|\n", s) if p]
def field(line, i):
    fl = line.split("|"); return fl[i] if len(fl) > i else ""
def set_field(line, i, v):
    fl = line.split("|")
    while len(fl) <= i: fl.append("")
    fl[i] = v; return "|".join(fl)
def rebuild(lines): return "\r".join(lines) + "\r"
def in_year(dtm): return dtm[:4] == Y
folders = sorted(d for d in os.listdir(a.src) if os.path.isdir(os.path.join(a.src, d)))
# pass 1: eligibility, in fixed order
elig_msgs = []; elig_pats = []
for d in folders:
    files = sorted(glob.glob(os.path.join(a.src, d, "*.hl7"))); pat_in_year = False
    for f in files:
        L = segs(read(f)); msh9 = field(L[0], 8) if L else ""
        if a.cls in ("NV", "CS") and msh9.startswith("ORU"):
            ok = any(l.startswith("OBX|") and field(l, 3).split("^")[0] in CODES and in_year(field(l, 14)) for l in L)
            if ok: elig_msgs.append(f)
        if a.cls in ("TZa", "TZb"):
            ok = any((l.startswith("OBX|") and in_year(field(l, 14))) or (l.startswith("PV1|") and (in_year(field(l, 44)) or in_year(field(l, 45)))) or (l.startswith("EVN|") and in_year(field(l, 2))) for l in L)
            if ok: elig_msgs.append(f)
        if any((l.startswith("OBX|") and in_year(field(l, 14))) or (l.startswith("PV1|") and in_year(field(l, 44))) or (l.startswith("EVN|") and in_year(field(l, 2))) for l in L): pat_in_year = True
    if pat_in_year: elig_pats.append(d)
rng = random.Random(a.seed); manifest = []; touched = set()
def rec(f, op, seg, fld, before, after): manifest.append({"file": os.path.relpath(f, a.src), "op": op, "segment": seg, "field": fld, "before": before, "after": after, "cls": a.cls, "seed": a.seed})
def dtm_tz(v): return v + "-0800" if v and re.fullmatch(r"\d{8,14}", v) else v
if a.cls in ("NV", "CS", "TZa"):
    n = len(elig_msgs); k = round(a.severity * n); chosen = set(rng.sample(elig_msgs, k)) if k else set()
    for f in sorted(chosen):
        L = segs(read(f)); out = []
        for l in L:
            if a.cls == "NV" and l.startswith("OBX|") and field(l, 3).split("^")[0] in CODES:
                rec(f, "edit", "OBX", 5, field(l, 5), ""); l = set_field(l, 5, "")
            elif a.cls == "CS" and (l.startswith("OBX|") or l.startswith("OBR|")):
                i = 3 if l.startswith("OBX|") else 4; v = field(l, i)
                if v.endswith("^LN"): rec(f, "edit", l[:3], i, v, v[:-2] + "LNC"); l = set_field(l, i, v[:-2] + "LNC")
            elif a.cls == "TZa":
                for seg_name, idxs in (("OBX", (14,)), ("PV1", (44, 45)), ("EVN", (2,))):
                    if l.startswith(seg_name + "|"):
                        for i in idxs:
                            v = field(l, i)
                            if in_year(v): rec(f, "edit", seg_name, i, v, dtm_tz(v)); l = set_field(l, i, dtm_tz(v))
            out.append(l)
        write(os.path.join(a.out, os.path.relpath(f, a.src)), rebuild(out)); touched.add(os.path.relpath(os.path.dirname(f), a.src))
    for d in sorted(touched):  # every message of a touched folder is written, edited or not (spec section 1)
        for f in glob.glob(os.path.join(a.src, d, "*.hl7")):
            dest = os.path.join(a.out, d, os.path.basename(f))
            if not os.path.exists(dest): write(dest, read(f))
    units = {"eligible": n, "injected": k}
elif a.cls in ("DOB", "NEG", "SPL"):
    n = len(elig_pats); k = round(a.severity * n); chosen = sorted(rng.sample(elig_pats, k)) if k else []
    for d in chosen:
        files = sorted(glob.glob(os.path.join(a.src, d, "*.hl7")))
        if a.cls == "SPL":
            dates = sorted({field(l, i) for f in files for l in segs(read(f)) for i in ((14,) if l.startswith("OBX|") else (44,) if l.startswith("PV1|") else (2,) if l.startswith("EVN|") else ()) if in_year(field(l, i))})
            cut = rng.choice(dates); new_mrn = d + "-2"
        for f in files:
            L = segs(read(f)); out = []
            msg_date = next((field(l, i) for l in L for i in ((2,) if l.startswith("EVN|") else (14,) if l.startswith("OBX|") else (44,) if l.startswith("PV1|") else ()) if field(l, i)), "")
            for l in L:
                if l.startswith("PID|"):
                    if a.cls == "DOB": rec(f, "edit", "PID", 7, field(l, 7), ""); l = set_field(l, 7, "")
                    if a.cls == "NEG": rec(f, "edit", "PID", 5, field(l, 5), "ZZNEG^ZZNEG"); l = set_field(l, 5, "ZZNEG^ZZNEG")
                    if a.cls == "SPL" and msg_date and msg_date >= cut:
                        v = field(l, 3); nv = new_mrn + v[len(d):] if v.startswith(d) else v
                        rec(f, "edit", "PID", 3, v, nv); l = set_field(l, 3, nv)
                out.append(l)
            write(os.path.join(a.out, os.path.relpath(f, a.src)), rebuild(out))
        touched.add(d)
    units = {"eligible": n, "injected": k, "patients": chosen if k <= 50 else len(chosen)}
elif a.cls == "MRG":
    n = len(elig_pats); k = round(a.severity * n); k -= k % 2; chosen = rng.sample(elig_pats, k) if k else []
    pairs = [(chosen[i], chosen[i + 1]) for i in range(0, k, 2)]
    for surv, absorbed in pairs:
        for d in (surv, absorbed):
            for f in sorted(glob.glob(os.path.join(a.src, d, "*.hl7"))):
                dest = os.path.join(a.out, surv, (os.path.basename(f) if d == surv else absorbed[:8] + "_" + os.path.basename(f)))
                write(dest, read(f))
                if d != surv: rec(f, "move", "", "", os.path.relpath(f, a.src), os.path.relpath(dest, a.out))
        first = sorted(glob.glob(os.path.join(a.src, surv, "*.hl7")))[0]; L = segs(read(first)); ts = field(L[0], 6)
        a40 = "\r".join([f"MSH|^~\\&|SYNTH|CLINIC|FHIR|PAPER2|{ts}||ADT^A40^ADT_A39|ADT-MERGE-{surv[:8]}|P|2.8", f"EVN|A40|{ts}", f"PID|1||{surv}^^^CLINIC^MR", f"MRG|{absorbed}^^^CLINIC^MR"]) + "\r"
        dest = os.path.join(a.out, surv, "zzzz_merge_A40.hl7"); write(dest, a40); rec(dest, "add", "", "", "", os.path.relpath(dest, a.out))
        touched.add(surv); touched.add(absorbed)
    units = {"eligible": n, "injected": k, "pairs": len(pairs)}
elif a.cls == "TZb":
    # graded receiver zone: the sampled messages are converted under the wrong zone (run.json "zone"), every other message under the right one
    # (run.json "zone_right"); no byte is edited, so inversion is the identity. Every message of a touched folder is written; zone_wrong.txt
    # lists the sampled files (relative paths) for the runner.
    n = len(elig_msgs); k = round(a.severity * n); chosen = set(rng.sample(elig_msgs, k)) if k else set()
    for f in sorted(chosen):
        rec(f, "zone", "", "", "America/New_York", "America/Los_Angeles"); touched.add(os.path.basename(os.path.dirname(f)))
    for d in sorted(touched):
        for f in sorted(glob.glob(os.path.join(a.src, d, "*.hl7"))): write(os.path.join(a.out, d, os.path.basename(f)), read(f))
    os.makedirs(a.out, exist_ok=True); open(os.path.join(a.out, "zone_wrong.txt"), "w").write("".join(os.path.relpath(f, a.src) + "\n" for f in sorted(chosen)))
    units = {"eligible": n, "injected": k}
elif a.cls == "NONE":
    units = {"eligible": 0, "injected": 0}
else: sys.exit("unknown class")
os.makedirs(a.out, exist_ok=True)
with open(os.path.join(a.out, "manifest.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["file", "op", "segment", "field", "before", "after", "cls", "seed"]); w.writeheader(); w.writerows(manifest)
run = {"cls": a.cls, "severity": a.severity, "seed": a.seed, "year": a.year, "src": a.src, "zone": "America/Los_Angeles" if a.cls == "TZb" else "America/New_York", "zone_right": "America/New_York",
       "units": units, "manifest_rows": len(manifest), "touched_folders": sorted(touched), "touched_count": len(touched)}
json.dump(run, open(os.path.join(a.out, "run.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in run.items() if k != "touched_folders"}))
