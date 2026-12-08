#!/usr/bin/env python3
"""Patient-cluster bootstrap for the difference in CMS165 performance rate between two scorings of the same population.
Resamples patients with replacement (the patient is the cluster), recomputes both rates and their difference, reports the
percentile interval. Usage: python3 scripts/bootstrap_delta.py REF_LABEL TEST_LABEL [B=2000] [seed=20261208]"""
import json, sys, os, random
ref_l, test_l = sys.argv[1], sys.argv[2]; B = int(sys.argv[3]) if len(sys.argv) > 3 else 2000; seed = int(sys.argv[4]) if len(sys.argv) > 4 else 20261208
def load(lab):
    pp = json.load(open(f"results/raw/score_{lab}/per_patient.json")); mp = f"results/raw/idmap_{lab}.json"
    if os.path.exists(mp): m = json.load(open(mp)); pp = {m.get(k, k): v for k, v in pp.items()}
    return pp
R, T = load(ref_l), load(test_l); ids = sorted(set(R) & set(T))
def row(pp, i):
    d = pp[i]; return (d.get("denominator", 0) - d.get("denominator-exclusion", 0), d.get("numerator", 0))
rows = [(row(R, i), row(T, i)) for i in ids]
def rates(sample):
    dr = sum(r[0][0] for r in sample); nr = sum(r[0][1] for r in sample); dt = sum(r[1][0] for r in sample); nt = sum(r[1][1] for r in sample)
    return nr / dr, nt / dt
r0, t0 = rates(rows); rng = random.Random(seed); deltas = []
n = len(rows)
for _ in range(B):
    s = [rows[rng.randrange(n)] for _ in range(n)]; a, b = rates(s); deltas.append(b - a)
deltas.sort(); lo, hi = deltas[int(0.025 * B)], deltas[int(0.975 * B) - 1]
print(f"patients {n}; {ref_l} rate {r0:.4f}; {test_l} rate {t0:.4f}; delta {100*(t0-r0):+.2f} pp; 95% patient-cluster bootstrap [{100*lo:+.2f}, {100*hi:+.2f}] pp; B={B}, seed={seed}")
