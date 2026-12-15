#!/usr/bin/env python3
"""Delta machinery (stage 6; direction-table definition of a component delta): signed changes in DEN, DENEX, NUM and the rate between a
reference scoring and a test scoring, each with a 95% patient-cluster percentile bootstrap interval. Ids are the UNION of both scorings:
a patient absent from one side counts as zeros there (an absorbed patient leaves scoring; a split fragment <MRN>-2 enters as a new id).
Clusters are delivered identifiers with the split suffix (-2) removed, so a fragment resamples with its patient; when the test run's
injection manifest carries merge rows, the two partners of each merge form one cluster (pairs read from the manifest's move rows, never
from the source). No bundle is touched; this is analysis after scoring. Writes results/delta_<TEST>.json and prints one line per component.
Usage: python3 scripts/bootstrap_components.py REF_LABEL TEST_LABEL [B=2000] [seed=20261208] [--manifest pkgs/v2inj/<LABEL>/manifest.csv]"""
import json, os, random, sys, collections
ref_l, test_l = sys.argv[1], sys.argv[2]; B = int(sys.argv[3]) if len(sys.argv) > 3 else 2000; seed = int(sys.argv[4]) if len(sys.argv) > 4 else 20261208
def load(lab):
    pp = json.load(open(f"results/raw/score_{lab}/per_patient.json")); mp = f"results/raw/idmap_{lab}.json"
    if os.path.exists(mp): m = json.load(open(mp)); pp = {m.get(k, k): v for k, v in pp.items()}
    return pp
R, T = load(ref_l), load(test_l)
def base(i): return i.split("/")[-1].rsplit("-2", 1)[0] if i.split("/")[-1].endswith("-2") else i.split("/")[-1]
pair_of = {}  # absorbed base id -> survivor base id, from the manifest's merge move rows (file "<absorbed>/x.hl7" moved into "<survivor>/...")
if "--manifest" in sys.argv:
    import csv
    for r in csv.DictReader(open(sys.argv[sys.argv.index("--manifest") + 1])):
        if r["op"] == "move": pair_of[r["before"].split("/")[0]] = r["after"].split("/")[0]
def cluster_key(i):
    b = base(i); return pair_of.get(b, b)
clusters = collections.defaultdict(list)
for i in set(R) | set(T): clusters[cluster_key(i)].append(i)
merged_pairs = len(set(pair_of.values()))
keys = sorted(clusters)
def vec(pp, i):
    d = pp.get(i, {}); return (d.get("denominator", 0), d.get("denominator-exclusion", 0), d.get("numerator", 0))
cl = [(tuple(map(sum, zip(*(vec(R, i) for i in clusters[k])))), tuple(map(sum, zip(*(vec(T, i) for i in clusters[k]))))) for k in keys]
def totals(sample):
    r = [sum(x[0][j] for x in sample) for j in range(3)]; t = [sum(x[1][j] for x in sample) for j in range(3)]
    rr = r[2] / (r[0] - r[1]) if r[0] - r[1] else 0.0; tr = t[2] / (t[0] - t[1]) if t[0] - t[1] else 0.0
    return (t[0] - r[0], t[1] - r[1], t[2] - r[2], 100 * (tr - rr)), r, t
d0, r0, t0 = totals(cl); rng = random.Random(seed); n = len(cl); boots = [[] for _ in range(4)]
for _ in range(B):
    s = [cl[rng.randrange(n)] for _ in range(n)]; d, _, _ = totals(s)
    for j in range(4): boots[j].append(d[j])
names = ["DEN", "DENEX", "NUM", "rate_pp"]; out = {"ref": ref_l, "test": test_l, "clusters": n, "merge_pairs_clustered": merged_pairs, "B": B, "seed": seed, "ref_totals": r0, "test_totals": t0, "deltas": {}}
for j, nm in enumerate(names):
    b = sorted(boots[j]); lo, hi = b[int(0.025 * B)], b[int(0.975 * B) - 1]
    out["deltas"][nm] = {"delta": d0[j], "lo": lo, "hi": hi, "excludes_zero": lo > 0 or hi < 0}
    print(f"{nm}: delta {d0[j]:+.2f} [{lo:+.2f}, {hi:+.2f}] {'EXCLUDES 0' if lo > 0 or hi < 0 else 'includes 0'}")
print(f"ref DEN {r0[0]} DENEX {r0[1]} NUM {r0[2]} | test DEN {t0[0]} DENEX {t0[1]} NUM {t0[2]} | clusters {n}")
os.makedirs("results", exist_ok=True); json.dump(out, open(f"results/delta_{test_l}.json", "w"), indent=1)
