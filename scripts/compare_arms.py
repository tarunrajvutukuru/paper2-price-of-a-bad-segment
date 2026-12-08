#!/usr/bin/env python3
"""Patient-level comparison of two CMS165 scorings (per_patient.json from scripts/score_batches.py).
Every patient is placed in exactly one class; classes are defined before looking at the data.
Usage: python3 scripts/compare_arms.py REF_LABEL TEST_LABEL [--map-dir DIR]
  labels under results/raw/score_<label>/per_patient.json. Keys are "Patient/<id>"; a round-trip scoring is keyed by the
  converter-generated Patient id, so --map-dir names the scored bundle directory: each bundle's Patient identifier of type MR
  (the MRN, equal to the Synthea patient id) is read and the test keys are rewritten to it (map cached in results/raw/idmap_<TEST>.json).
Writes results/compare_<REF>_vs_<TEST>.md and .csv."""
import json, sys, csv
import os, glob
ref_l, test_l = sys.argv[1], sys.argv[2]
map_dir = sys.argv[sys.argv.index("--map-dir") + 1] if "--map-dir" in sys.argv else None
P = ["initial-population", "denominator", "denominator-exclusion", "numerator"]
ref = json.load(open(f"results/raw/score_{ref_l}/per_patient.json"))
if os.path.exists(f"results/raw/idmap_{ref_l}.json"):  # reference scored before MRN keying: apply its cached map
    _m = json.load(open(f"results/raw/idmap_{ref_l}.json")); ref = {_m.get(k, k): v for k, v in ref.items()}
test = json.load(open(f"results/raw/score_{test_l}/per_patient.json"))
if map_dir:
    cache = f"results/raw/idmap_{test_l}.json"
    if os.path.exists(cache): idmap = json.load(open(cache))
    else:
        idmap = {}
        for fp in glob.glob(os.path.join(map_dir, "*.json")):
            for e in json.load(open(fp)).get("entry", []):
                r = e["resource"]
                if r["resourceType"] == "Patient":
                    mr = [i["value"] for i in r.get("identifier", []) if any(c.get("code") == "MR" for c in i.get("type", {}).get("coding", []))]
                    if mr: idmap["Patient/" + r["id"]] = "Patient/" + mr[0]
                    break
        json.dump(idmap, open(cache, "w"))
    unmapped = [k for k in test if k not in idmap]
    test = {idmap.get(k, k): v for k, v in test.items()}
    print(f"id map: {len(idmap)} patients mapped, {len(unmapped)} test keys unmapped")
def tup(d): return tuple(int(d.get(p, 0)) for p in P)
def classify(r, t):
    if r == t: return "identical"
    if r[0] == 1 and t[0] == 0: return "IPP lost in test"
    if r[0] == 0 and t[0] == 1: return "IPP gained in test"
    if r[2] == 1 and t[2] == 0:
        return "exclusion not carried; controlled -> numerator" if t[3] == 1 else "exclusion not carried; uncontrolled"
    if r[2] == 0 and t[2] == 1: return "exclusion gained in test"
    if r[3] != t[3]: return "numerator differs, same IPP/DEN/DENEX"
    return "other"
rows, counts = [], {}
ids = sorted(set(ref) | set(test))
if "--subset-to-test" in sys.argv:  # the test scoring covers a subset (e.g. IPP patients only); compare on that subset
    ids = sorted(set(test)); ref = {k: v for k, v in ref.items() if k in test}
for i in ids:
    r, t = tup(ref.get(i, {})), tup(test.get(i, {}))
    c = classify(r, t)
    if i not in ref or i not in test: c = "missing in one arm"
    counts[c] = counts.get(c, 0) + 1
    if c != "identical": rows.append((i, c, *r, *t))
tot_r = [sum(tup(v)[k] for v in ref.values()) for k in range(4)]
tot_t = [sum(tup(v)[k] for v in test.values()) for k in range(4)]
with open(f"results/compare_{ref_l}_vs_{test_l}.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["patient", "class"] + [f"ref_{p}" for p in P] + [f"test_{p}" for p in P]); w.writerows(rows)
md = [f"# Patient-level comparison: {ref_l} (reference) vs {test_l} (test)", "",
      f"Patients: {len(ids)} (ref {len(ref)}, test {len(test)})", "",
      "| population | ref | test |", "| --- | --- | --- |"] + [f"| {p} | {a} | {b} |" for p, a, b in zip(P, tot_r, tot_t)] + ["",
      "| class | patients |", "| --- | --- |"] + [f"| {c} | {n} |" for c, n in sorted(counts.items(), key=lambda x: -x[1])] + ["",
      f"Non-identical patients listed in results/compare_{ref_l}_vs_{test_l}.csv"]
open(f"results/compare_{ref_l}_vs_{test_l}.md", "w").write("\n".join(md) + "\n")
print("\n".join(md))
