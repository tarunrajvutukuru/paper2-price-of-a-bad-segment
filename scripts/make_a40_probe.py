#!/usr/bin/env python3
"""A40 probe for step 6 (does the receiver see a merge under c2+?). One ADT^A40 built exactly as scripts/inject.py builds the MRG
class's merge message (MSH, EVN, PID survivor, MRG absorbed), plus one A04 for each of the two patients, so the receiver has both
records. Writes tests/v2_probe_a40/ (flat, first converter) and pkgs/v2/a40probe/A/S0043/ (one folder, as the MRG class leaves the
absorbed patient's messages in the survivor's folder). Then: python3 scripts/show_a40_probe.py OUT_DIR for each converter's output."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
from v2seg import seg, msh, pid, pv1
FLAT = "tests/v2_probe_a40"; TREE = "pkgs/v2/a40probe/A/S0043"
for d in (FLAT, TREE): shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
T1, T2, T3 = "20260310090000", "20260412100000", "20260601120000"
surv, absorbed = "S0043", "A0044"
def a04(mrn, fam, giv, dob, sex, vn, t):
    return [msh("ADT", "A04", "A04-" + mrn, t), seg("EVN", {1: "A04", 2: t}), pid(mrn, fam, giv, dob, sex), pv1(vn, t, "")]
a40 = [f"MSH|^~\\&|SYNTH|CLINIC|FHIR|PAPER2|{T3}||ADT^A40^ADT_A39|ADT-MERGE-{surv}|P|2.8", f"EVN|A40|{T3}",
       f"PID|1||{surv}^^^CLINIC^MR", f"MRG|{absorbed}^^^CLINIC^MR"]
msgs = {"0000_adt_A04.hl7": a04(surv, "Probe", "Survivor", "19600101", "F", "VS1", T1),
        "0001_adt_A04.hl7": a04(absorbed, "Probe", "Absorbed", "19700202", "M", "VA1", T2),
        "0002_adt_A40.hl7": a40}
for name, lines in msgs.items():
    m = "\r".join(lines) + "\r"
    open(os.path.join(TREE, name), "w", newline="").write(m)
    open(os.path.join(FLAT, name), "w", newline="").write(m)
print("a40 probe written:", ", ".join(msgs))
