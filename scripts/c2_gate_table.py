#!/usr/bin/env python3
"""Gate table: four components for both measures, c1 reference beside c2+,
with rule 3 counts and the R-step counts.
Usage: python3 scripts/c2_gate_table.py REF OUT R_STEPS_JSON"""
import json, re, sys, glob
ref, out, rsteps = sys.argv[1:4]
arm = sys.argv[4] if len(sys.argv) > 4 else "c2+"
KEYS = ("initial-population", "denominator", "denominator-exclusion", "numerator")
def pops(lab, m):
    t = open("results/score_rt_%s_A_%s.md" % (lab, m)).read()
    vals = []
    for k in KEYS:
        g = re.search(r"\| %s \| (\d+) \|" % k, t)
        vals.append(int(g.group(1)) if g else None)
    return vals
def r3(lab):
    fs = glob.glob("results/raw/assemble_%s_A.jsonl" % lab)
    if not fs: return "n/a"
    return sum(json.loads(l).get("rule3_applied", 0) for f in fs for l in open(f) if l.strip())
print("\n## c2+ clean-arm gate: four components beside the first converter's clean arm")
print("| measure | arm | IPP | DEN | DENEX | NUM |")
print("|---|---|---|---|---|---|")
for m in ("cms165", "cms122"):
    for lab, name in ((ref, "c1 (" + ref + ")"), (out, arm)):
        print("| %s | %s | %s |" % (m.upper(), name, " | ".join(str(x) for x in pops(lab, m))))
print("rule 3 applied: c1 %s; c2+ %s" % (r3(ref), r3(out)))
import os
nr = "results/raw/score_rt_%s_A_cms165/no_record.json" % out
if os.path.exists(nr): print("patients with no record under this arm (empty bundle, in no population):", json.load(open(nr))["no_record"])
print("R-step counts (full stream):", open(rsteps).read().strip())
