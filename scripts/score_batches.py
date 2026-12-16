#!/usr/bin/env python3
"""Score a directory of patient bundles with fqm-execution in batches and aggregate population counts.
Usage: python3 scripts/score_batches.py --bundle MEASURE_BUNDLE --patients DIR --label LABEL [--batch 400] [--start 2026-01-01 --end 2026-12-31]
Engine: fqm-execution 1.8.6 with profile trust ON (default); input must be profile-tagged by scripts/tag_profiles.py. A failing batch is re-run patient by patient so one bad record cannot lose a batch; failures are listed. Writes results/score_<label>.json (per-batch and total counts, timing)
and results/score_<label>.md (summary table). Per-patient population membership is kept in results/raw/score_<label>/ for component-level comparison."""
import argparse, glob, json, os, subprocess, time, datetime, shutil, tempfile
from concurrent.futures import ThreadPoolExecutor
POPS = ["initial-population","denominator","denominator-exclusion","denominator-exception","numerator"]

def mrn_keys(files):
    """Map 'Patient/<id>' -> 'Patient/<MRN>' for every bundle in files, using the Patient identifier of type MR when present
    (round-trip bundles: converter-generated id, MRN = Synthea id). Bundles without an MR identifier keep their own id."""
    m = {}
    for f in files:
        try:
            for e in json.load(open(f)).get("entry", []):
                r = e["resource"]
                if r["resourceType"] == "Patient":
                    mr = [i["value"] for i in r.get("identifier", []) if any(c.get("code") == "MR" for c in i.get("type", {}).get("coding", []))]
                    if mr: m["Patient/" + r["id"]] = "Patient/" + mr[0]
                    break
        except Exception: pass
    return m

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
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--keep-raw", action="store_true", help="keep raw MeasureReports (confirmatory runs: holdout seeds, holdout population); otherwise they are hashed to raw.sha256 and removed after the summary is written (retention rule 2026-12-12)")
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(a.patients, "*.json")))
    if a.limit: files = files[:a.limit]
    rawdir = os.path.join("results", "raw", f"score_{a.label}"); os.makedirs(rawdir, exist_ok=True)
    # patients with no record at all (an empty assembled bundle: no Patient resource, e.g. every message of the patient unconvertible
    # in a structural arm) are not scorable; they are counted, listed, and belong to no population (2026-12-16)
    def empty_bundle(f):
        head = open(f).read(400); return '"entry": []' in head or '"entry":[]' in head
    no_record = [os.path.basename(f)[:-5] for f in files if empty_bundle(f)]
    if no_record:
        files = [f for f in files if os.path.basename(f)[:-5] not in set(no_record)]
        json.dump({"label": a.label, "no_record": len(no_record), "patients": no_record}, open(os.path.join(rawdir, "no_record.json"), "w"))
        print(f"NO_RECORD {a.label}: {len(no_record)} patients with an empty bundle (no Patient resource): not scored, in no population")
    totals = {p: 0 for p in POPS}; per_patient = {}; batches = []; failures = []; t0 = time.time()
    def run_batch(i):
        chunk = files[i:i+a.batch]; mrs = []; local_fail = []
        with tempfile.TemporaryDirectory() as td:
            for f in chunk: os.symlink(os.path.abspath(f), os.path.join(td, os.path.basename(f)))
            out = os.path.join(rawdir, f"batch_{i//a.batch:04d}.json")
            cmd = ["fqm-execution","reports","-m",a.bundle,"--patients-directory",td,"-s",a.start,"-e",a.end,"-o",out]
            tb = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and os.path.exists(out):
            find_mrs(json.load(open(out)), mrs)
        else:
            for f in chunk:
                o1 = os.path.join(rawdir, "single_" + os.path.basename(f))
                r1 = subprocess.run(["fqm-execution","reports","-m",a.bundle,"-p",f,"-s",a.start,"-e",a.end,"-o",o1], capture_output=True, text=True)
                if r1.returncode == 0 and os.path.exists(o1): find_mrs(json.load(open(o1)), mrs)
                else: local_fail.append({"patient": os.path.basename(f), "error": (r1.stderr or r1.stdout)[-300:]})
        dt = time.time() - tb
        pp = {}; bc = {p: 0 for p in POPS}; bg = {}; keymap = mrn_keys(chunk)
        for mr in mrs:
            pid = (mr.get("subject") or {}).get("reference", "?"); pid = keymap.get(pid, pid); c = {}
            for gi, g in enumerate(mr.get("group", [])):
                gid = g.get("id") or f"group_{gi+1}"; bg.setdefault(gid, {p: 0 for p in POPS})
                for p in g.get("population", []):
                    code = p.get("code", {}).get("coding", [{}])[0].get("code")
                    if code in POPS: c[code] = p.get("count", 0); bg[gid][code] += p.get("count", 0)
            pp[pid] = c  # per patient: the LAST group's counts (exact for single-group measures; by_group in the summary carries every group)
            for p in POPS: bc[p] += c.get(p, 0)
        print(f"batch {i//a.batch}: {len(chunk)} patients, {len(mrs)} reports, {dt:.0f}s, IPP {bc['initial-population']} DEN {bc['denominator']} DENEX {bc['denominator-exclusion']} NUM {bc['numerator']}", flush=True)
        return {"batch": i//a.batch, "n": len(chunk), "reports": len(mrs), "seconds": round(dt, 1), "by_group": bg, **bc}, pp, local_fail
    by_group = {}
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for brec, pp, lf in ex.map(run_batch, range(0, len(files), a.batch)):
            batches.append(brec); per_patient.update(pp); failures.extend(lf)
            for p in POPS: totals[p] += brec[p]
            for gid, gc in brec.get("by_group", {}).items():
                by_group.setdefault(gid, {p: 0 for p in POPS})
                for p in POPS: by_group[gid][p] += gc[p]
    elapsed = time.time() - t0
    den_eff = totals["denominator"] - totals["denominator-exclusion"]
    rate = totals["numerator"] / den_eff if den_eff else None
    summary = {"label": a.label, "date": datetime.date.today().isoformat(), "bundle": a.bundle, "patients_dir": a.patients, "patients": len(files),
               "period": [a.start, a.end], "engine": "fqm-execution 1.8.6 (profile trust on; input tagged by scripts/tag_profiles.py)", "workers": a.workers, "batch_size": a.batch, "totals": totals, "failures": failures,
               "denominator_after_exclusions": den_eff, "rate": rate, "by_group": by_group, "elapsed_seconds": round(elapsed, 1), "batches": batches}
    json.dump(summary, open(f"results/score_{a.label}.json", "w"), indent=1)
    json.dump(per_patient, open(os.path.join(rawdir, "per_patient.json"), "w"))
    import hashlib
    raws = sorted(glob.glob(os.path.join(rawdir, "batch_*.json")) + glob.glob(os.path.join(rawdir, "single_*.json")))
    with open(os.path.join(rawdir, "raw.sha256"), "w") as fh:
        for r in raws: fh.write(hashlib.sha256(open(r, "rb").read()).hexdigest() + "  " + os.path.basename(r) + "\n")
    if not a.keep_raw:
        for r in raws: os.remove(r)
    md = [f"# Score: {a.label}", "", f"{summary['date']} · {len(files)} patients · period {a.start} to {a.end} · {summary['engine']} · {elapsed:.0f}s", "",
          "| population | count |", "| --- | --- |"] + [f"| {p} | {totals[p]} |" for p in POPS] + [f"| denominator after exclusions | {den_eff} |", f"| rate | {rate if rate is None else round(rate, 4)} |"]
    open(f"results/score_{a.label}.md", "w").write("\n".join(md) + "\n")
    print(f"failures: {len(failures)}"); print(f"TOTAL {a.label}: IPP {totals['initial-population']} DEN {totals['denominator']} DENEX {totals['denominator-exclusion']} NUM {totals['numerator']} rate {rate} in {elapsed:.0f}s")
    if len(by_group) > 1:
        for gid, gc in by_group.items():
            de = gc["denominator"] - gc["denominator-exclusion"]
            print(f"TOTAL {a.label} {gid}: IPP {gc['initial-population']} DEN {gc['denominator']} DENEX {gc['denominator-exclusion']} NUM {gc['numerator']} rate {gc['numerator']/de if de else None}")
if __name__ == "__main__": main()
