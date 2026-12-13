#!/usr/bin/env python3
"""Session 10 converter probes (before the injector spec; predictions in decisions-log 2026-12-13):
(1) coding-system NAME variants on OBX-3 (BP and HbA1c), PV1-4 and PRB-3, from one real patient's clean messages;
(2) the same patient's clean messages, to be converted twice with two receiver zones (America/New_York, America/Los_Angeles).
Writes tests/v2_probe_session10/<variant>/<mrn>/*.hl7. Usage: python3 scripts/make_converter_probes3.py SRC_ARM_DIR MRN OUT_DIR"""
import os, sys, glob, re, shutil
src, mrn, out = sys.argv[1:4]
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s): open(f, "w", encoding="utf-8", newline="").write(s)
def edit(s, fn):
    parts = re.split(r"(\r\n|\r|\n)", s); return "".join(fn(p) if not re.fullmatch(r"\r\n|\r|\n", p) else p for p in parts)
def swap_system(line, seg_name, idx, old, new):
    if not line.startswith(seg_name + "|"): return line
    fl = line.split("|")
    if len(fl) > idx and fl[idx].endswith("^" + old): fl[idx] = fl[idx][: -len(old)] + new
    return "|".join(fl)
files = sorted(glob.glob(os.path.join(src, mrn, "*.hl7")))
oru = [f for f in files if "oru" in os.path.basename(f)][:6]; adt = [f for f in files if "adt" in os.path.basename(f)][:3]; ppr = [f for f in files if "ppr" in os.path.basename(f)][:3]
variants = {"obx_LN": ("OBX", 3, "LN", "LN"), "obx_LOINC": ("OBX", 3, "LN", "LOINC"), "obx_LNC": ("OBX", 3, "LN", "LNC"), "obx_99LOINC": ("OBX", 3, "LN", "99LOINC"), "obx_v3loinc": ("OBX", 3, "LN", "v3-loinc"),
            "pv1_SCT": ("PV1", 4, "SCT", "SCT"), "pv1_SNM": ("PV1", 4, "SCT", "SNM"), "pv1_SNOMED": ("PV1", 4, "SCT", "SNOMED"),
            "prb_SCT": ("PRB", 3, "SCT", "SCT"), "prb_SNOMED": ("PRB", 3, "SCT", "SNOMED"), "prb_SNM": ("PRB", 3, "SCT", "SNM")}
for name, (seg_name, idx, old, new) in variants.items():
    d = os.path.join(out, name, mrn); os.makedirs(d, exist_ok=True)
    pick = oru if seg_name == "OBX" else adt if seg_name == "PV1" else ppr
    for f in pick:
        s = edit(read(f), lambda l: swap_system(l, seg_name, idx, old, new))
        if seg_name == "OBX": s = edit(s, lambda l: swap_system(l, "OBR", 4, old, new))
        write(os.path.join(d, os.path.basename(f)), s)
d = os.path.join(out, "zone_clean", mrn); os.makedirs(d, exist_ok=True)
for f in oru + adt + ppr: shutil.copy(f, d)
for v in sorted(os.listdir(out)): print(v, len(glob.glob(os.path.join(out, v, mrn, "*.hl7"))))
