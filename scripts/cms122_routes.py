#!/usr/bin/env python3
"""CMS122 numerator route split on a scored population. For every IPP patient of a score label, run fqm-execution in detailed
mode and record the engine's verdict on the three numerator definitions ("Has Most Recent Glycemic Status Assessment Without
Result", "Has Most Recent Elevated Glycemic Status Assessment", "Has No Record Of Glycemic Status Assessment") plus Denominator
Exclusions and Numerator. Nothing is read off the CQL by hand. Writes results/cms122_routes_<label>.csv and .md.
Usage: python3 scripts/cms122_routes.py SCORE_LABEL BUNDLE_DIR MEASURE_BUNDLE [--workers 4] [--start 2026-01-01 --end 2026-12-31]
  SCORE_LABEL: results/raw/score_<label>/per_patient.json gives the IPP list. BUNDLE_DIR holds *<mrn>*.json."""
import json, sys, glob, os, subprocess, collections, tempfile, csv, datetime
from concurrent.futures import ThreadPoolExecutor
a = sys.argv; label, bdir, mb = a[1:4]
W = int(a[a.index("--workers") + 1]) if "--workers" in a else 4
start = a[a.index("--start") + 1] if "--start" in a else "2026-01-01"; end = a[a.index("--end") + 1] if "--end" in a else "2026-12-31"
DEFS = ["Has Most Recent Glycemic Status Assessment Without Result", "Has Most Recent Elevated Glycemic Status Assessment",
        "Has No Record Of Glycemic Status Assessment", "Denominator Exclusions", "Numerator"]
def truthy(s):
    v = s.get("final"); r = s.get("raw")
    if isinstance(r, list): return len(r) > 0
    if isinstance(v, str): return v.upper() == "TRUE"
    return bool(v)
def verdicts(bundle):
    out = tempfile.mktemp(suffix=".json")
    subprocess.run(["fqm-execution", "detailed", "-m", mb, "-p", bundle, "-s", start, "-e", end, "-o", out], capture_output=True)
    res = {}
    try: d = json.load(open(out))
    except Exception: return None
    finally:
        if os.path.exists(out): os.remove(out)
    def walk(o):
        if isinstance(o, dict):
            for s in o.get("statementResults", []):
                if s.get("statementName") in DEFS: res[s["statementName"]] = truthy(s)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d); return res
pp = json.load(open(f"results/raw/score_{label}/per_patient.json"))
ipp = [k.split("/")[-1] for k, v in pp.items() if v.get("initial-population")]
files = {}
for m in ipp:
    g = glob.glob(os.path.join(bdir, f"*{m}*.json")); files[m] = g[0] if g else None
def one(m):
    f = files[m]; return m, (verdicts(f) if f else None)
rows = []
with ThreadPoolExecutor(max_workers=W) as ex:
    for m, v in ex.map(one, ipp): rows.append((m, v))
cnt = collections.Counter(); missing = 0
for m, v in rows:
    if v is None: missing += 1; continue
    key = tuple(int(bool(v.get(d))) for d in DEFS); cnt[key] += 1
hdr = ["mrn"] + DEFS
with open(f"results/cms122_routes_{label}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(hdr)
    for m, v in rows: w.writerow([m] + [("" if v is None else int(bool(v.get(d)))) for d in DEFS])
tot = collections.Counter()
for key, n in cnt.items():
    for d, k in zip(DEFS, key): tot[d] += n * k
md = [f"# CMS122 numerator routes: {label}", "", f"{datetime.date.today()} · {len(ipp)} IPP patients · fqm-execution detailed, period {start} to {end} · {missing} without a bundle", "",
      "| definition | patients TRUE |", "|---|---|"] + [f"| {d} | {tot[d]} |" for d in DEFS] + ["", "Route combinations (no result, elevated, no record, DENEX, NUM): count", ""] + [f"- {key}: {n}" for key, n in sorted(cnt.items(), key=lambda x: -x[1])]
open(f"results/cms122_routes_{label}.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
