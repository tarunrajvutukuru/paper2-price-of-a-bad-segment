#!/usr/bin/env python3
"""Session 5, item 2.6: "where it dies". For every patient whose CMS165 membership differs between a reference scoring and a test
scoring, run the engine in detailed mode on both bundles and record which named CQL definitions evaluate TRUE (or non-empty) in
the reference and FALSE (or empty) in the test, and vice versa. The engine's own statement verdicts are the attribution; nothing is
read off the CQL by hand. Writes results/where_it_dies_<label>.md and .csv.
Usage: python3 scripts/where_it_dies.py COMPARE_CSV REF_BUNDLE_DIR TEST_BUNDLE_DIR MEASURE_BUNDLE LABEL [--start 2026-01-01 --end 2026-12-31]
  COMPARE_CSV from scripts/compare_arms.py (non-identical patients). REF_BUNDLE_DIR holds *<mrn>*.json (Synthea tagged); TEST_BUNDLE_DIR holds <mrn>.json."""
import json, sys, csv, glob, os, subprocess, collections, tempfile
a = sys.argv; cmp_csv, ref_dir, test_dir, mb, label = a[1:6]
start = a[a.index("--start") + 1] if "--start" in a else "2026-01-01"; end = a[a.index("--end") + 1] if "--end" in a else "2026-12-31"
def truthy(s):
    v = s.get("final"); r = s.get("raw")
    if isinstance(r, list): return len(r) > 0
    if isinstance(v, str): return v.upper() == "TRUE"
    return bool(v)
def verdicts(bundle):
    out = tempfile.mktemp(suffix=".json")
    subprocess.run(["fqm-execution", "detailed", "-m", mb, "-p", bundle, "-s", start, "-e", end, "-o", out], capture_output=True)
    d = json.load(open(out)); os.remove(out); res = {}
    def walk(o):
        if isinstance(o, dict):
            for s in o.get("statementResults", []): res[(s.get("libraryName"), s.get("statementName"))] = truthy(s)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d); return res
rows = list(csv.DictReader(open(cmp_csv)))
lost = collections.Counter(); gained = collections.Counter(); per = []
for i, r in enumerate(rows):
    mrn = r["patient"].split("/")[-1]
    ref_fp = glob.glob(os.path.join(ref_dir, f"*{mrn}*.json")); test_fp = os.path.join(test_dir, mrn + ".json")
    if not ref_fp or not os.path.exists(test_fp): per.append((mrn, r["class"], "bundle missing")); continue
    R, T = verdicts(ref_fp[0]), verdicts(test_fp)
    l = sorted(k for k in R if R[k] and not T.get(k, False)); g = sorted(k for k in T if T[k] and not R.get(k, False))
    for k in l: lost[k] += 1
    for k in g: gained[k] += 1
    per.append((mrn, r["class"], "; ".join(f"{a}::{b}" for a, b in l), "; ".join(f"{a}::{b}" for a, b in g)))
    print(f"{i+1}/{len(rows)} {mrn[:8]} {r['class']}: lost {len(l)} defs, gained {len(g)}", flush=True)
with open(f"results/where_it_dies_{label}.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["patient", "class", "true_in_ref_false_in_test", "true_in_test_false_in_ref"]); w.writerows(per)
md = [f"# Where it dies: {label}", "", f"{len(rows)} non-identical patients from {cmp_csv}; engine fqm-execution detailed, period {start} to {end}.", "",
      "## Definitions TRUE in the reference and FALSE in the test (count of patients)", "", "| library | definition | patients |", "| --- | --- | --- |"]
md += [f"| {k[0]} | {k[1]} | {n} |" for k, n in lost.most_common()]
md += ["", "## Definitions TRUE in the test and FALSE in the reference", "", "| library | definition | patients |", "| --- | --- | --- |"]
md += [f"| {k[0]} | {k[1]} | {n} |" for k, n in gained.most_common()]
open(f"results/where_it_dies_{label}.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
