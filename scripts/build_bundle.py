#!/usr/bin/env python3
"""Build a measure bundle with VSAC value sets expanded under a pinned manifest.

Usage:
  python3 scripts/build_bundle.py --measure-dir pkgs/cms2 --manifest ecqm-fhir-update-2025

Reads every `valueset "Name": 'url'` declaration in <measure-dir>/cql/*.cql (this covers
value sets used only at run time, which dataRequirements can miss), expands each at VSAC
under the given manifest, and appends the ValueSet resources to the measure package bundle
(<measure-dir>/*-FHIR.json). Writes:
  pkgs/<measure>_<manifest>.json           the bundle fqm-execution consumes
  evidence/valuesets_<measure>_<manifest>_<date>.txt   one line per value set: oid, version, codes, manifest
Downloads go through curl because python.org Python on this laptop has no SSL certificates.
Key: ~/.vsac_key (or env VSAC_KEY). Nothing in this script depends on the current date except the evidence filename.
"""
import argparse, glob, json, os, re, subprocess, sys, datetime

VSAC = "https://cts.nlm.nih.gov/fhir"

def key():
    k = os.environ.get("VSAC_KEY")
    if not k:
        with open(os.path.expanduser("~/.vsac_key")) as f:
            k = f.read().strip()
    return k

def curl_json(url, apikey):
    out = subprocess.run(["curl", "-sS", "-u", f"apikey:{apikey}", url], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"curl failed for {url}: {out.stderr}")
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        sys.exit(f"non-JSON response for {url}: {out.stdout[:300]}")

def expand(oid, manifest, apikey):
    """Full expansion under a manifest, following count/offset paging if VSAC pages."""
    base = f"{VSAC}/ValueSet/{oid}/$expand?manifest=http://cts.nlm.nih.gov/fhir/Library/{manifest}"
    vs = curl_json(base, apikey)
    if vs.get("resourceType") != "ValueSet":
        sys.exit(f"{oid}: unexpected response {json.dumps(vs)[:300]}")
    exp = vs.setdefault("expansion", {})
    contains = exp.get("contains", [])
    total = exp.get("total")
    offset = len(contains)
    while total is not None and offset < total:
        page = curl_json(f"{base}&offset={offset}", apikey)
        more = page.get("expansion", {}).get("contains", [])
        if not more:
            break
        contains.extend(more)
        offset = len(contains)
    exp["contains"] = contains
    return vs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--measure-dir", required=True)
    ap.add_argument("--manifest", required=True, help="VSAC manifest id, e.g. ecqm-fhir-update-2025")
    ap.add_argument("--out", help="output bundle path (default pkgs/<measure>_<manifest>.json)")
    a = ap.parse_args()

    mdir = a.measure_dir.rstrip("/")
    name = os.path.basename(mdir)
    pkg = glob.glob(os.path.join(mdir, "*-FHIR.json"))
    if len(pkg) != 1:
        sys.exit(f"expected one *-FHIR.json in {mdir}, found {pkg}")
    bundle = json.load(open(pkg[0]))

    urls = []
    for cql in sorted(glob.glob(os.path.join(mdir, "cql", "*.cql"))):
        for m in re.finditer(r"^valueset\s+\"[^\"]+\"\s*:\s*'([^']+)'", open(cql, encoding="utf-8").read(), re.M):
            u = m.group(1).split("|")[0]
            if u not in urls:
                urls.append(u)
    if not urls:
        sys.exit("no valueset declarations found in cql/")

    apikey = key()
    today = datetime.date.today().isoformat()
    out = a.out or os.path.join("pkgs", f"{name}_{a.manifest}.json")
    ev = os.path.join(os.environ.get("P2_SCRATCH", "evidence"), f"valuesets_{name}_{a.manifest}_{today}.txt")

    entries = [e for e in bundle.get("entry", []) if e.get("resource", {}).get("resourceType") != "ValueSet"]
    lines = [f"Value sets for {name} expanded under VSAC manifest {a.manifest} on {today} by scripts/build_bundle.py",
             f"source package: {os.path.basename(pkg[0])}; declarations read from {mdir}/cql/*.cql",
             "oid | version | codes | status"]
    for u in urls:
        oid = u.rsplit("/", 1)[-1]
        vs = expand(oid, a.manifest, apikey)
        n = len(vs["expansion"]["contains"])
        entries.append({"resource": vs})
        lines.append(f"{oid} | {vs.get('version')} | {n} | {vs.get('status')}")
        print(f"  {oid}  v{vs.get('version')}  {n} codes")
    bundle["entry"] = entries
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(bundle, open(out, "w"))
    open(ev, "w").write("\n".join(lines) + "\n")
    print(f"wrote {out} ({len(urls)} value sets) and {ev}")

if __name__ == "__main__":
    main()
