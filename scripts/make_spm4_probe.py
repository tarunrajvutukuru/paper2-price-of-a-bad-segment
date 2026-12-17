#!/usr/bin/env python3
"""Behaviour probe 4 (Observation category with and without SPM-4) for the second converter: copies two generated (synthetic)
ORU^R01 messages from the clean stream, the first (sorted by patient folder) whose OBX reads LOINC 4548-4 and whose SPM-4 is
filled, and the first whose OBX reads 8480-6 with no SPM-4. Writes tests/v2_probe_spm4/with_spm4.hl7 and without_spm4.hl7."""
import os, shutil
SRC = "pkgs/v2/cm3/A"; OUT = "tests/v2_probe_spm4"; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
def segs(p): return open(p, newline="").read().replace("\n", "\r").split("\r")
want = {"with_spm4": None, "without_spm4": None}
for pat in sorted(os.listdir(SRC)):
    pd = os.path.join(SRC, pat)
    for f in sorted(os.listdir(pd)):
        if not f.endswith("_oru_R01.hl7"): continue
        S = segs(os.path.join(pd, f)); obx = [s.split("|")[3].split("^")[0] for s in S if s.startswith("OBX|") and len(s.split("|")) > 3]
        spm4 = any(s.startswith("SPM|") and len(s.split("|")) > 4 and s.split("|")[4] for s in S)
        if want["with_spm4"] is None and "4548-4" in obx and spm4: want["with_spm4"] = os.path.join(pd, f)
        if want["without_spm4"] is None and "8480-6" in obx and not spm4: want["without_spm4"] = os.path.join(pd, f)
    if all(want.values()): break
for k, p in want.items(): shutil.copyfile(p, os.path.join(OUT, k + ".hl7")); print(k, "<-", os.path.relpath(p, SRC))
