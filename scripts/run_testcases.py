#!/usr/bin/env python3
"""Run CMS official test cases through fqm-execution and compare populations.

Usage:
  python3 scripts/run_testcases.py --bundle pkgs/cms2_ecqm-fhir-update-2025.json --cases pkgs/tc --label cms2_ecqm-fhir-update-2025 [--limit 1]

Each test case folder holds one patient Bundle that also contains the expected MeasureReport
(period + population counts). For each case: run `fqm-execution reports` with that period,
read the produced MeasureReport, compare each population count. Writes:
  results/testcases_<label>.md     per-case table (tracked)
  evidence/testcases_<label>_<date>.txt   summary line + diffs
Override the engine command with --cmd if the CLI flags differ; placeholders {bundle} {case} {start} {end} {out}.
"""
import argparse, glob, json, os, subprocess, sys, datetime, shutil

DEFAULT_CMD = "fqm-execution reports -m {bundle} -p {case} -s {start} -e {end} -o {out}"
POPS = ["initial-population", "denominator", "denominator-exclusion", "denominator-exception", "numerator", "numerator-exclusion"]

def find_mr(obj):
    if isinstance(obj, dict):
        if obj.get("resourceType") == "MeasureReport":
            return obj
        for v in obj.values():
            r = find_mr(v)
            if r: return r
    elif isinstance(obj, list):
        for v in obj:
            r = find_mr(v)
            if r: return r
    return None

def counts(mr):
    c = {}
    for g in mr.get("group", []):
        for p in g.get("population", []):
            code = p.get("code", {}).get("coding", [{}])[0].get("code")
            if code: c[code] = p.get("count", 0)
    return c

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--cases", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--cmd", default=DEFAULT_CMD)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()

    if shutil.which(a.cmd.split()[0]) is None:
        sys.exit(f"{a.cmd.split()[0]} not on PATH")
    files = sorted(glob.glob(os.path.join(a.cases, "*", "*.json")))
    if a.limit: files = files[:a.limit]
    os.makedirs("results/raw", exist_ok=True)
    rows, diffs = [], []
    for f in files:
        case = os.path.basename(f).replace(".json", "")
        tc = json.load(open(f))
        exp_mr = find_mr(tc)
        if not exp_mr:
            rows.append((case, "NO EXPECTED MR", "")); continue
        start, end = exp_mr["period"]["start"][:10], exp_mr["period"]["end"][:10]
        exp = counts(exp_mr)
        out = os.path.join("results", "raw", f"{a.label}__{case}.json")
        cmd = a.cmd.format(bundle=a.bundle, case=f, start=start, end=end, out=out)
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(out):
            rows.append((case, "ENGINE ERROR", (r.stderr or r.stdout)[-300:].replace("\n", " "))); diffs.append(case); continue
        got_mr = find_mr(json.load(open(out)))
        got = counts(got_mr) if got_mr else {}
        mism = [f"{p}: exp {exp[p]} got {got.get(p, 'absent')}" for p in POPS if p in exp and exp[p] != got.get(p)]
        rows.append((case, "MATCH" if not mism else "DIFF", "; ".join(mism)))
        if mism: diffs.append(case)
        print(f"{'MATCH' if not mism else 'DIFF '} {case} {'; '.join(mism)}")

    n, ok = len(rows), sum(1 for r in rows if r[1] == "MATCH")
    today = datetime.date.today().isoformat()
    summary = f"{today} {a.label}: {ok} of {n} test cases MATCH (bundle {a.bundle}; engine cmd: {a.cmd.split()[0]})"
    md = [f"# Test cases: {a.label}", "", summary, "", "| case | result | detail |", "| --- | --- | --- |"] + [f"| {c} | {s} | {d} |" for c, s, d in rows]
    open(os.path.join(os.environ.get("P2_SCRATCH", "results"), f"testcases_{a.label}.md"), "w").write("\n".join(md) + "\n")
    open(os.path.join(os.environ.get("P2_SCRATCH", "evidence"), f"testcases_{a.label}_{today}.txt"), "w").write(summary + "\n" + ("diffs: " + ", ".join(diffs) if diffs else "no diffs") + "\n")
    print(summary)

if __name__ == "__main__":
    main()
