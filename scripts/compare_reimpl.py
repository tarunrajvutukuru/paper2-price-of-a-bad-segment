#!/usr/bin/env python3
"""Compare the re-implementation's per-patient CSV with the engine's per_patient.json; classify every difference."""
import json, csv, sys, collections
re_rows = {r["patient"]: r for r in csv.DictReader(open(sys.argv[1]))}
eng = json.load(open(sys.argv[2])); eng = {k.split("/")[-1]: v for k, v in eng.items()}
P = ["initial-population", "denominator", "denominator-exclusion", "numerator"]; cls = collections.Counter(); diffs = []
for pid, e in eng.items():
    r = re_rows.get(pid)
    if r is None: cls["missing in reimpl"] += 1; continue
    a = tuple(int(e.get(p, 0)) for p in P); b = tuple(int(r[p]) for p in P)
    if a == b: cls["identical"] += 1; continue
    k = "IPP differs" if a[0] != b[0] else ("DENEX differs" if a[2] != b[2] else "NUM differs")
    cls[k] += 1; diffs.append((pid, k, a, b))
print(dict(cls)); [print("  ", d) for d in diffs[:15]]
csv.writer(open(sys.argv[3], "w", newline="")).writerows([("patient", "class", "engine", "reimpl")] + diffs)
