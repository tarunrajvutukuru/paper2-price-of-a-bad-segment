#!/usr/bin/env python3
"""MeasureReport-level splice (run plan, 2026-12-14): a run row scores only the bundles the defect touched (the identity-group closure,
pkgs/v2asm/inj_<LABEL>/new) and takes the clean arm's per-patient results for every other patient. Licensed by the subset-equals-full
check (every untouched bundle is canonically identical to the clean arm's, evidence/subset_equals_full_2026-12-14.md) and gated per class
by the both-ways comparison (scripts/run_injected.sh SCOPE=both). fqm-execution scores each patient bundle independently.
Usage: python3 scripts/splice_scores.py REF_LABEL TOUCHED_LABEL OUT_LABEL RUN_JSON NEW_DIR
  REF_LABEL: clean arm scoring (rt_cm3_A_<M>); TOUCHED_LABEL: scoring of NEW_DIR only; OUT_LABEL: spliced result written as if scored whole.
Rule: drop every clean-arm patient whose base MRN (strip a trailing -2) is a touched folder; add every patient of the touched scoring."""
import json, sys, os, glob
P = ["initial-population", "denominator", "denominator-exclusion", "denominator-exception", "numerator"]
ref_l, tch_l, out_l, run_json, new_dir = sys.argv[1:6]
touched = set(json.load(open(run_json))["touched_folders"])
def load(label, map_dir=None):
    pp = json.load(open(f"results/raw/score_{label}/per_patient.json")); mp = f"results/raw/idmap_{label}.json"
    if os.path.exists(mp): m = json.load(open(mp)); pp = {m.get(k, k): v for k, v in pp.items()}
    elif map_dir:
        m = {}
        for fp in glob.glob(os.path.join(map_dir, "*.json")):
            for e in json.load(open(fp)).get("entry", []):
                r = e["resource"]
                if r["resourceType"] == "Patient":
                    mr = [i["value"] for i in r.get("identifier", []) if any(c.get("code") == "MR" for c in i.get("type", {}).get("coding", []))]
                    if mr: m["Patient/" + r["id"]] = "Patient/" + mr[0]
                    break
        json.dump(m, open(mp, "w")); pp = {m.get(k, k): v for k, v in pp.items()}
    return pp
def base(k): i = k.split("/")[-1]; return i[:-2] if i.endswith("-2") else i
ref = load(ref_l); tch = load(tch_l, new_dir)
kept = {k: v for k, v in ref.items() if base(k) not in touched}; dropped = len(ref) - len(kept)
out = dict(kept); out.update(tch)
totals = {p: sum(int(v.get(p, 0)) for v in out.values()) for p in P}
den_eff = totals["denominator"] - totals["denominator-exclusion"] - totals["denominator-exception"]; rate = totals["numerator"] / den_eff if den_eff else None
os.makedirs(f"results/raw/score_{out_l}", exist_ok=True); json.dump(out, open(f"results/raw/score_{out_l}/per_patient.json", "w"))
summary = {"label": out_l, "spliced": True, "ref": ref_l, "touched_label": tch_l, "touched_folders": len(touched), "ref_patients": len(ref), "ref_dropped": dropped,
           "touched_patients": len(tch), "patients": len(out), "totals": totals, "denominator_effective": den_eff, "rate": rate}
json.dump(summary, open(f"results/score_{out_l}.json", "w"), indent=1)
md = [f"# {out_l} (spliced: {ref_l} minus {dropped} touched patients, plus {len(tch)} scored touched bundles)", "", "| population | count |", "| --- | --- |"] + \
     [f"| {p} | {totals[p]} |" for p in P] + [f"| denominator after exclusions | {den_eff} |", f"| rate | {rate if rate is None else round(rate, 4)} |"]
open(f"results/score_{out_l}.md", "w").write("\n".join(md) + "\n")
print(f"TOTAL {out_l}: " + " ".join(f"{p}={totals[p]}" for p in P) + f" rate={rate if rate is None else round(rate, 4)} (ref {len(ref)} - {dropped} + touched {len(tch)} = {len(out)})")
