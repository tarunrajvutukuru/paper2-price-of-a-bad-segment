#!/usr/bin/env python3
"""Stage 4d join-rule proof fixtures (PROTOCOL.md "Stage 4d join rule", four cases; expectations written 2026-12-12 before the run).
Builds message folders from REAL generator output (pkgs/v2/<label>/A) by copying and editing PID-3 / PID-7 and adding one A40.
These are labelled fixtures for the four proofs, not the defect injector.
Usage: python3 scripts/make_join_proofs.py SRC_ARM_DIR P_MRN Q_MRN OUT_DIR
  OUT_DIR/<case folder>/*.hl7 ; cases: 1_clean, 2_dob_missing, 3_merge, 4_split
"""
import os, sys, glob, re, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2seg import msh, seg
src, P, Q, out = sys.argv[1:5]
def read(f): return open(f, encoding="utf-8", newline="").read()
def write(f, s): open(f, "w", encoding="utf-8", newline="").write(s)
def edit_lines(s, fn):
    parts = re.split(r"(\r\n|\r|\n)", s)
    return "".join(fn(p) if not re.fullmatch(r"\r\n|\r|\n", p) else p for p in parts)
def set_field(line, seg_name, idx, value):
    if not line.startswith(seg_name + "|"): return line
    fl = line.split("|")
    while len(fl) <= idx: fl.append("")
    fl[idx] = value; return "|".join(fl)
def copy_case(name, mrns):
    d = os.path.join(out, name); os.makedirs(d, exist_ok=True)
    for m in mrns:
        for f in glob.glob(os.path.join(src, m, "*.hl7")): shutil.copy(f, os.path.join(d, m + "_" + os.path.basename(f)))
    return d
# 1 clean
copy_case("1_clean", [P])
# 2 missing DOB: PID-7 blank in every message
d = copy_case("2_dob_missing", [P])
for f in glob.glob(os.path.join(d, "*.hl7")): write(f, edit_lines(read(f), lambda l: set_field(l, "PID", 7, "")))
# 3 wrongful merge: P and Q messages plus one A40 (PID-3 = P, MRG-1 = Q), receiver applies it
d = copy_case("3_merge", [P, Q])
ts = "20260102090000"
a40 = "\r".join([msh("ADT", "A40", "ADT-MERGE-" + P[:8], ts), seg("EVN", {1: "A40", 2: ts}),
                 seg("PID", {1: "1", 3: f"{P}^^^CLINIC^MR"}), seg("MRG", {1: f"{Q}^^^CLINIC^MR"})]) + "\r"
write(os.path.join(d, "zz_" + P + "_A40.hl7"), a40)
# 4 unmerged duplicate: P's ORU messages carry PID-3 = P-2; no A40
d = copy_case("4_split", [P]); P2 = P + "-2"; n = 0
for f in glob.glob(os.path.join(d, "*.hl7")):
    s = read(f)
    if "|ORU^R01^" in s.split("\r")[0].split("\n")[0]:
        write(f, edit_lines(s, lambda l: set_field(l, "PID", 3, f"{P2}^^^CLINIC^MR"))); n += 1
print("split: ORU messages relabelled", n)
for c in sorted(os.listdir(out)): print(c, len(glob.glob(os.path.join(out, c, "*.hl7"))))
