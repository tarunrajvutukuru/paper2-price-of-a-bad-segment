#!/usr/bin/env python3
"""H4 positive controls (PROTOCOL.md, H4 validation design): from a directory of clean bundles make two hand-made defective sets.
  date:   one Observation.effectiveDateTime per bundle replaced by a calendar-invalid value (2026-13-45T00:00:00-05:00): must be caught at level 1.
  gender: Patient.gender removed: must pass base R4 (optional there) and be caught at the US Core and QI-Core levels (gender 1..1 in US Core Patient).
Usage: python3 scripts/make_h4_positive_controls.py CLEAN_DIR OUT_DATE_DIR OUT_GENDER_DIR"""
import json, sys, os, glob
src, d1, d2 = sys.argv[1:4]; os.makedirs(d1, exist_ok=True); os.makedirs(d2, exist_ok=True); n1 = n2 = 0
for f in glob.glob(os.path.join(src, "*.json")):
    b = json.load(open(f)); done = False
    for e in b["entry"]:
        r = e["resource"]
        if not done and r["resourceType"] == "Observation" and "effectiveDateTime" in r: r["effectiveDateTime"] = "2026-13-45T00:00:00-05:00"; done = True; n1 += 1
    if not done:  # no Observation with a datetime: use the first Encounter's period start so every bundle carries the control defect
        for e in b["entry"]:
            r = e["resource"]
            if r["resourceType"] == "Encounter" and r.get("period", {}).get("start"): r["period"]["start"] = "2026-13-45T00:00:00-05:00"; done = True; n1 += 1; break
    json.dump(b, open(os.path.join(d1, os.path.basename(f)), "w"))
    b = json.load(open(f))
    for e in b["entry"]:
        r = e["resource"]
        if r["resourceType"] == "Patient" and "gender" in r: r.pop("gender"); n2 += 1
    json.dump(b, open(os.path.join(d2, os.path.basename(f)), "w"))
print(f"date control: {n1} edits; gender control: {n2} edits")
