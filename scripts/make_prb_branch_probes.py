#!/usr/bin/env python3
"""PRB branch probes for the c2+ author template (field-for-field check against the first converter's Condition.yml).
One PPR^PC1 message per probe, synthetic patient P0042, shaped like the generated stream (MSH, PID, PV1, PRB).
Writes tests/v2_probe_prb_branches/<probe>_ppr_PC1.hl7 (flat, first converter) and pkgs/v2/prbprobe/A/<probe>/0000_ppr_PC1.hl7
(patient folders, second converter). Expectations (what the first converter's Condition.yml predicts, written before any run) go to
tests/v2_probe_prb_branches_expected.json, outside the probe folder. No defect class edits a PRB field; these probes exercise branches
the clean stream never reaches, so the template's PRB mapping is shown equal to the first converter's on every branch, not only the clean one."""
import os, sys, json, shutil
sys.path.insert(0, os.path.dirname(__file__))
from v2seg import seg, msh
FLAT = "tests/v2_probe_prb_branches"; TREE = "pkgs/v2/prbprobe/A"; EXP = "tests/v2_probe_prb_branches_expected.json"
for d in (FLAT, TREE):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
T = "20261014093000"; ONS = "20240305101500"; ABT = "20250901120000"; ASR = "20240310080000"
CODE = "38341003^Hypertensive disorder, systemic arterial (disorder)^SCT"
PID = seg("PID", {1: "1", 3: "P0042^^^CLINIC^MR", 5: "Probe^Branch", 7: "19580415", 8: "M"})
def pv1(vn="V4200^^^CLINIC^VN"):
    f = {1: "1", 2: "O", 3: "CLINIC^^^CLINIC", 4: "185349003^Encounter for check up (procedure)^SCT", 44: T, 45: "20261014100000"}
    if vn: f[19] = vn
    return seg("PV1", f)
def prb(pid4, **o):
    f = {1: "AD", 2: T, 3: CODE, 4: pid4, 13: "confirmed", 14: "active", 16: ONS}
    for k, v in o.items():
        n = int(k[1:])
        if v is None: f.pop(n, None)
        else: f[n] = v
    return seg("PRB", f)
BASE = dict(cs="active", vs="confirmed", cat="problem-list-item", code="38341003", onset="set", abat="-", rec="set", asserted="-",
            sev="-", vn="V4200", enc="y")
probes = [  # (id, note, segments after MSH, expectations differing from BASE per Condition extID)
 ("B00", "baseline, as the stream", [PID, pv1(), prb("PRB-B00")], {"PRB-B00": {}}),
 ("B01", "PRB-14 empty, PRB-9 set: resolved", [PID, pv1(), prb("PRB-B01", f14=None, f9=ABT)], {"PRB-B01": dict(cs="resolved", abat="set")}),
 ("B02", "PRB-14 upper case, no PRB-9", [PID, pv1(), prb("PRB-B02", f14="ACTIVE")], {"PRB-B02": dict(cs="-")}),
 ("B03", "PRB-14 not a code, PRB-9 set", [PID, pv1(), prb("PRB-B03", f14="bogus", f9=ABT)], {"PRB-B03": dict(cs="resolved", abat="set")}),
 ("B04", "PRB-14 inactive, PRB-9 set: valid code wins", [PID, pv1(), prb("PRB-B04", f14="inactive", f9=ABT)], {"PRB-B04": dict(cs="inactive", abat="set")}),
 ("B05", "PRB-13 empty", [PID, pv1(), prb("PRB-B05", f13=None)], {"PRB-B05": dict(vs="-")}),
 ("B06", "PRB-13 not a code", [PID, pv1(), prb("PRB-B06", f13="xyz")], {"PRB-B06": dict(vs="-")}),
 ("B07", "PRB-13 entered-in-error", [PID, pv1(), prb("PRB-B07", f13="entered-in-error")], {"PRB-B07": dict(vs="entered-in-error")}),
 ("B08", "PRB-3 empty: encounter-diagnosis, no code", [PID, pv1(), prb("PRB-B08", f3=None)], {"PRB-B08": dict(cat="encounter-diagnosis", code="-")}),
 ("B09", "PRB-16 empty, PRB-17 text", [PID, pv1(), prb("PRB-B09", f16=None, f17="childhood")], {"PRB-B09": dict(onset="str:childhood")}),
 ("B10", "PRB-16 and PRB-17 empty", [PID, pv1(), prb("PRB-B10", f16=None)], {"PRB-B10": dict(onset="-")}),
 ("B11", "PRB-7 set: assertedDate", [PID, pv1(), prb("PRB-B11", f7=ASR)], {"PRB-B11": dict(asserted="set")}),
 ("B12", "PRB-26 set: severity", [PID, pv1(), prb("PRB-B12", f26="24484000^Severe^SCT")], {"PRB-B12": dict(sev="24484000")}),
 ("B13", "PRB-2 empty", [PID, pv1(), prb("PRB-B13", f2=None)], {"PRB-B13": dict(rec="-")}),
 ("B14", "PV1-19 empty, PID-18 set", [seg("PID", {1: "1", 3: "P0042^^^CLINIC^MR", 5: "Probe^Branch", 7: "19580415", 8: "M", 18: "ACCT42^^^CLINIC^AN"}),
         pv1(vn=None), prb("PRB-B14")], {"PRB-B14": dict(vn="ACCT42")}),
 ("B15", "PV1-19 and PID-18 empty: MSH-7", [PID, pv1(vn=None), prb("PRB-B15")], {"PRB-B15": dict(vn=T)}),
 ("B16", "two PRB segments, one resolved by PRB-9", [PID, pv1(), prb("PRB-B16a"), prb("PRB-B16b", f14=None, f9=ABT)],
         {"PRB-B16a": {}, "PRB-B16b": dict(cs="resolved", abat="set")}),
]
expected = {}
for pid_, note, segs, exp in probes:
    msg = "\r".join([msh("PPR", "PC1", "PPR-" + pid_, T)] + segs) + "\r"
    open(os.path.join(FLAT, pid_ + "_ppr_PC1.hl7"), "w", newline="").write(msg)
    os.makedirs(os.path.join(TREE, pid_)); open(os.path.join(TREE, pid_, "0000_ppr_PC1.hl7"), "w", newline="").write(msg)
    expected[pid_] = {"note": note, "conditions": {ext: {**BASE, **d} for ext, d in exp.items()}}
json.dump(expected, open(EXP, "w"), indent=1)
print("probes", len(probes), "conditions", sum(len(v["conditions"]) for v in expected.values()))
