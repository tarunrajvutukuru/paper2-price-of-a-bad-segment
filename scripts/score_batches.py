#!/usr/bin/env python3
"""Score a directory of patient bundles with fqm-execution in batches and aggregate population counts.
Usage: python3 scripts/score_batches.py --bundle MEASURE_BUNDLE --patients DIR --label LABEL [--batch 400] [--start 2026-01-01 --end 2026-12-31]
Engine pin: fqm-execution 1.8.6, --trust-meta-profile false (protocol/PROTOCOL.md). Writes results/score_<label>.json (per-batch and total counts, timing)
and results/score_<label>.md (summary table). Per-patient population membership is kept in results/raw/score_<label>/ for component-level comparison."""
import argparse, glob, json, os, subprocess, time, datetime, shutil, tempfile
POPS = ["initial-population","denominator","denominator-exclusion","denominator-exception","numerator"]
def find_mrs(o, acc):
    if isinstance(o, dict):
        if o.get("resourceType") == "MeasureReport": acc.append(o); return
        for v in o.values(): find_mrs(v, acc)
    elif isinstance(o, list):
        for v in o: find_mrs(v, acc)
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True); ap.add_argument("--patients", required=True); ap.add_argument("--label", required=True)
    ap.add_argument("--batch", type=int, default=400); ap.add_argument("--start", default="2026-01-01"); ap.add_argument("--end", default="2026-12-31")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(a.patients, "*.json")))
    if a.limit: files = files[:a.limit]
    rawdir = os.path.join("results", "raw", f"score_{a.label}"); os.makedirs(rawdir, exist_ok=True)
    totals = {p: 0 for p in POPS}; per_patient = {}; batches = []; t0 = time.time()
    for i in range(0, len(files), a.batch):
        chunk = files[i:i+a.batch]
        with tempfile.TemporaryDirectory() as td:
            for f in chunk: os.symlink(os.path.abspath(f), os.path.join(td, os.path.basename(f)))
            out = os.path.join(rawdir, f"batch_{i//a.batch:04d}.json")
            cmd = ["fqm-execution","reports","--trust-meta-profile","false","-m",a.bundle,"--patients-directory",td,"-s",a.start,"-e",a.end,"-o",out]
            tb = time.time(); r = subprocess.run(cmd, capture_output=True, text=True); dt = time.time() - tb
        if r.returncode != 0 or not os.path.exists(out):
            batches.append({"batch": i//a.batch, "n": len(chunk), "error": (r.stderr or r.stdout)[-500:]}); print(f"batch {i//a.batch}: ENGINE ERROR"); continue
        mrs = []; find_mrs(json.load(open(out)), mrs)
        bc = {p: 0 for p in POPS}
        for mr in mrs:
            pid = (mr.get("subject") or {}).get("reference", "?")
            c = {}
            for g in mr.get("group", []):
                for p in g.get("population", []):
                    code = p.get("code", {}).get("coding", [{}])[0].get("code")
                    if code in POPS: c[code] = p.get("count", 0)
            per_patient[pid] = c
            for p in POPS: bc[p] += c.get(p, 0)
        for p in POPS: totals[p] += bc[p]
        batches.append({"batch": i//a.batch, "n": len(chunk), "reports": len(mrs), "seconds": round(dt, 1), **bc})
        print(f"batch {i//a.batch}: {len(chunk)} patients, {len(mrs)} reports, {dt:.0f}s, IPP {bc['initial-population']} DEN {bc['denominator']} DENEX {bc['denominator-exclusion']} NUM {bc['numerator']}")
    elapsed = time.time() - t0
    den_eff = totals["denominator"] - totals["denominator-exclusion"]
    rate = totals["numerator"] / den_eff if den_eff else None
    summary = {"label": a.label, "date": datetime.date.today().isoformat(), "bundle": a.bundle, "patients_dir": a.patients, "patients": len(files),
               "period": [a.start, a.end], "engine": "fqm-execution 1.8.6 --trust-meta-profile false", "totals": totals,
               "denominator_after_exclusions": den_eff, "rate": rate, "elapsed_seconds": round(elapsed, 1), "batches": batches}
    json.dump(summary, open(f"results/score_{a.label}.json", "w"), indent=1)
    json.dump(per_patient, open(os.path.join(rawdir, "per_patient.json"), "w"))
    md = [f"# Score: {a.label}", "", f"{summary['date']} · {len(files)} patients · period {a.start} to {a.end} · {summary['engine']} · {elapsed:.0f}s", "",
          "| population | count |", "| --- | --- |"] + [f"| {p} | {totals[p]} |" for p in POPS] + [f"| denominator after exclusions | {den_eff} |", f"| rate | {rate if rate is None else round(rate, 4)} |"]
    open(f"results/score_{a.label}.md", "w").write("\n".join(md) + "\n")
    print(f"TOTAL {a.label}: IPP {totals['initial-population']} DEN {totals['denominator']} DENEX {totals['denominator-exclusion']} NUM {totals['numerator']} rate {rate} in {elapsed:.0f}s")
if __name__ == "__main__": main()
