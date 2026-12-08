#!/usr/bin/env python3
"""Acceptance item 8: deceased patients. Reads deceasedDateTime from every trimmed Synthea bundle and the per-patient membership
of the given scorings (keyed Patient/<MRN>). Expectation: no patient who died before the measurement period start is in IPP in any arm.
Usage: python3 scripts/check_deceased.py SRC_DIR PERIOD_START LABEL [LABEL ...]"""
import json, sys, glob, os
src, start, labels = sys.argv[1], sys.argv[2], sys.argv[3:]
death = {}
for fp in glob.glob(os.path.join(src, "*.json")):
    b = json.load(open(fp))
    for e in b.get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "Patient":
            death["Patient/" + r["id"]] = r.get("deceasedDateTime"); break
n_dead = sum(1 for v in death.values() if v)
pre = {k for k, v in death.items() if v and v[:10] < start}
during = {k for k, v in death.items() if v and v[:10] >= start}
print(f"patients {len(death)}; deceased {n_dead}; died before {start}: {len(pre)}; died on/after: {len(during)}")
ok = True
for lab in labels:
    pp = json.load(open(f"results/raw/score_{lab}/per_patient.json"))
    mp = f"results/raw/idmap_{lab}.json"   # scorings made before MRN keying: converter id -> MRN map from compare_arms.py
    if os.path.exists(mp):
        idmap = json.load(open(mp)); pp = {idmap.get(k, k): v for k, v in pp.items()}
    ipp_pre = [k for k in pre if pp.get(k, {}).get("initial-population", 0) == 1]
    ipp_during = [k for k in during if pp.get(k, {}).get("initial-population", 0) == 1]
    missing = [k for k in death if k not in pp]
    print(f"{lab}: IPP among pre-period deaths = {len(ipp_pre)} (expected 0); IPP among in-period deaths = {len(ipp_during)}; patients absent from scoring = {len(missing)}")
    if ipp_pre: ok = False; print("  FAIL:", ipp_pre[:5])
print("RESULT:", "PASS" if ok else "FAIL")
