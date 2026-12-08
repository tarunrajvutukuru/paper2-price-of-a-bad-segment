#!/usr/bin/env python3
"""Session 7 probes, set 2: PR1 across ADT triggers and field fills; IN1 fuller. tests/v2_probe_session7b/."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from v2seg import *
OUT = "tests/v2_probe_session7b"; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
P = dict(mrn="P0007", family="Probe", given="Seven", dob="19580415", sex="M"); T = "20261014093000"
def write(name, lines): open(os.path.join(OUT, name), "w", newline="").write("\r".join(lines) + "\r")
def pr1(set_id, code, text, system, ts, ftype="P", method="", ident=""):
    f = {1: str(set_id), 3: f"{code}^{text}^{system}", 5: ts, 6: ftype}
    if method: f[2] = method
    if ident: f[19] = ident
    return seg("PR1", f)
def adt(trig, extra, pclass="O"):
    return [msh("ADT", trig, "PRB2" + trig, T), seg("EVN", {1: trig, 2: T}), pid(**P),
            pv1("V7001", T, "20261014100000", pclass, "185349003^Encounter for check up^SCT")] + extra
for trig in ("A01", "A03", "A04", "A08"):
    write(f"pr1_{trig}_min.hl7", adt(trig, [pr1(1, "90937", "Hemodialysis repeated evaluation", "CPTM", T)], "I" if trig != "A04" else "O"))
    write(f"pr1_{trig}_full.hl7", adt(trig, [pr1(1, "90937", "Hemodialysis repeated evaluation", "CPTM", T, "P", "CPTM", "PRC7001^^CLINIC")], "I" if trig != "A04" else "O"))
# PR1 with DG1 before it (group order), v2.5.1 version string, and with ROL absent
write("pr1_A08_after_dg1.hl7", adt("A08", [dg1(1, "N18.6", "End stage renal disease", "I10", T), pr1(1, "90937", "Hemodialysis repeated evaluation", "CPTM", T, "P", "CPTM", "PRC7001^^CLINIC")], "I"))
lines = adt("A01", [pr1(1, "90937", "Hemodialysis repeated evaluation", "CPTM", T, "P", "CPTM", "PRC7001^^CLINIC")], "I")
lines[0] = msh("ADT", "A01", "PRB2A01v25", T, version="2.5.1"); write("pr1_A01_full_v251.hl7", lines)
# IN1 fuller, in A01 and A04
def in1_full(): return seg("IN1", {1: "1", 2: "MCRB^Medicare Part B^CLINIC", 3: "MCR^^CLINIC", 4: "Medicare", 7: "8005551212", 8: "GRP001", 12: "20260101", 13: "20261231",
                                   15: "MB", 16: "Probe^Seven", 17: "SEL", 18: "19580415", 36: "POL7001", 47: "T", 49: "INS7001^^^CLINIC^MB"})
write("in1_A01_full.hl7", adt("A01", [in1_full()], "I")); write("in1_A04_full.hl7", adt("A04", [in1_full()]))
print("wrote", len(os.listdir(OUT)))
