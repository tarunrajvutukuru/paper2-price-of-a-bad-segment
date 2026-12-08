#!/usr/bin/env python3
"""Rebuild the v2 probe messages with the field-safe builder. One synthetic patient P0001:
ADT^A01 with PV1-4 office-visit type and DG1 hypertension with onset; ORU^R01 with BP as two OBX."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from v2seg import *
OUT = "tests/v2_samples"; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
P = dict(mrn="P0001", family="Deck", given="One", dob="19760301", sex="F")
def write(name, lines): open(os.path.join(OUT, name), "w").write("\r".join(lines) + "\r")
write("adt_a01_officevisit_dg1.hl7", [
    msh("ADT", "A01", "MSG0001", "20260310090000-0500"), seg("EVN", {1: "A01", 2: "20260310090000-0500"}),
    pid(**P), pv1("V0001", "20260310090000-0500", "20260310091500-0500", "O", "185349003^Encounter for check up^SCT"),
    dg1(1, "1201005", "Benign essential hypertension", "SCT", "20240101")])
write("oru_bp_two_obx.hl7", [
    msh("ORU", "R01", "MSG0002", "20260510090000-0400"), pid(**P),
    pv1("V0002", "20260510090000-0400", "20260510091500-0400", "O", "185349003^Encounter for check up^SCT"),
    obr(1, "85354-9", "Blood pressure panel", "LN", "20260510090000-0400"),
    obx(1, "8480-6", "Systolic blood pressure", "LN", 128, "mm[Hg]", "20260510090000-0400"),
    obx(2, "8462-4", "Diastolic blood pressure", "LN", 78, "mm[Hg]", "20260510090000-0400")])
write("oru_bp_no_tz.hl7", [
    msh("ORU", "R01", "MSG0003", "20260510090000"), pid(**P),
    pv1("V0002", "20260510090000", "20260510091500", "O", "185349003^Encounter for check up^SCT"),
    obr(1, "85354-9", "Blood pressure panel", "LN", "20260510090000"),
    obx(1, "8480-6", "Systolic blood pressure", "LN", 128, "mm[Hg]", "20260510090000"),
    obx(2, "8462-4", "Diastolic blood pressure", "LN", 78, "mm[Hg]", "20260510090000")])
write("ppr_pc1_prb_htn.hl7", [
    msh("PPR", "PC1", "MSG0004", "20260310090000-0500"), pid(**P),
    pv1("V0001", "20260310090000-0500", "20260310091500-0500", "O", "185349003^Encounter for check up^SCT"),
    prb(1, "1201005", "Benign essential hypertension", "SCT", "20240101", "PRB0001")])
print("wrote", sorted(os.listdir(OUT)))
