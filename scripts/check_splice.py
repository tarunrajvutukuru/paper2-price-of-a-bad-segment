#!/usr/bin/env python3
"""Both-ways gate for the MeasureReport-level splice (one row per class at 20%): the full-population scoring of a run row and its spliced
scoring must agree exactly on every patient and every component. Usage: python3 scripts/check_splice.py FULL_LABEL SPLICED_LABEL MAP_DIR
Writes results/raw/splice_check_<FULL_LABEL>.txt; prints SPLICE CHECK PASS|FAIL."""
import json, sys, os, glob
P = ["initial-population", "denominator", "denominator-exclusion", "denominator-exception", "numerator"]
full_l, sp_l, map_dir = sys.argv[1:4]
def load(label, map_dir=None):
    pp = json.load(open(f"results/raw/score_{label}/per_patient.json")); mp = f"results/raw/idmap_{label}.json"
    if os.path.exists(mp): m = json.load(open(mp)); return {m.get(k, k): v for k, v in pp.items()}
    if map_dir:
        m = {}
        for fp in glob.glob(os.path.join(map_dir, "*.json")):
            for e in json.load(open(fp)).get("entry", []):
                r = e["resource"]
                if r["resourceType"] == "Patient":
                    mr = [i["value"] for i in r.get("identifier", []) if any(c.get("code") == "MR" for c in i.get("type", {}).get("coding", []))]
                    if mr: m["Patient/" + r["id"]] = "Patient/" + mr[0]
                    break
        json.dump(m, open(mp, "w")); return {m.get(k, k): v for k, v in pp.items()}
    return pp
full = load(full_l, map_dir); sp = load(sp_l)
only_full = sorted(set(full) - set(sp)); only_sp = sorted(set(sp) - set(full))
diff = sorted(k for k in full if k in sp and any(int(full[k].get(p, 0)) != int(sp[k].get(p, 0)) for p in P))
ok = not only_full and not only_sp and not diff
line = f"{full_l} vs {sp_l}: patients full {len(full)} spliced {len(sp)}; only full {len(only_full)}; only spliced {len(only_sp)}; differing {len(diff)}; {'PASS' if ok else 'FAIL'}"
open(f"results/raw/splice_check_{full_l}.txt", "w").write(line + "\n" + "".join(f"  diff {k} full={full[k]} spliced={sp[k]}\n" for k in diff[:20]) + "".join(f"  only_full {k}\n" for k in only_full[:20]) + "".join(f"  only_spliced {k}\n" for k in only_sp[:20]))
print(line); print("SPLICE CHECK", "PASS" if ok else "FAIL")
