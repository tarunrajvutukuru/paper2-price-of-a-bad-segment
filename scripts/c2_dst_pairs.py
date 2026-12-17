#!/usr/bin/env python3
"""Pair every date that differs between the first converter (cm5) and c2+ (c2p) assembled clean arms by wall-clock time.
Reports, per type, the offset each arm wrote, the (date, hour) of each pair, and anything unpaired. Usage: python3 scripts/c2_dst_pairs.py"""
import json, os, sys, collections, re
from multiprocessing import Pool
REF, TEST = "pkgs/v2asm/cm5/A", "pkgs/v2asm/c2p/A"
F = {"Condition": ("onsetDateTime", "abatementDateTime"), "Encounter": ("period.start", "period.end"),
     "Observation": ("effectiveDateTime", "effectivePeriod.start", "effectivePeriod.end"), "DiagnosticReport": ("effectiveDateTime", "issued", "effectivePeriod.start", "effectivePeriod.end")}
def get(r, k):
    for p in k.split("."): r = (r or {}).get(p) if isinstance(r, dict) else None
    return r
def vals(fp):
    c = collections.Counter()
    for e in json.load(open(fp))["entry"]:
        r = e["resource"]; t = r["resourceType"]
        for k in F.get(t, ()):
            v = get(r, k)
            if isinstance(v, str): c[(t, k, v)] += 1
    return c
def one(f):
    a, b = vals(os.path.join(REF, f)), vals(os.path.join(TEST, f))
    return f, list((a - b).elements()), list((b - a).elements())
def norm(v):  # wall time without offset or fractional seconds
    m = re.match(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(\.\d+)?(.*)$", v); return (m.group(1), m.group(3)) if m else (v, "")
if __name__ == "__main__":
    files = sorted(f for f in os.listdir(REF) if f.endswith(".json"))
    out = collections.Counter(); hours = collections.Counter(); unpaired = []; pats = set(); first_cond = None
    with Pool(8) as p:
        for i, (f, ra, tb) in enumerate(p.imap(one, files, chunksize=100)):
            if not ra and not tb: continue
            pats.add(f)
            if first_cond is None and any(x[0] == "Condition" for x in ra + tb): first_cond = (i, f)
            pool = collections.Counter((t, k, norm(v)[0]) for t, k, v in tb)
            offs_b = collections.defaultdict(list)
            for t, k, v in tb: offs_b[(t, k, norm(v)[0])].append(norm(v)[1])
            for t, k, v in ra:
                w, o = norm(v); key = (t, k, w)
                if pool[key] > 0:
                    pool[key] -= 1; ob = offs_b[key].pop(0); out[(t, o, ob)] += 1; hours[(w[:10], w[11:13])] += 1
                else: unpaired.append((f, t, k, v))
            for key, n in pool.items():
                if n > 0: unpaired.append((f, key[0], key[1], "test-only " + key[2]))
    print("patients with a differing date:", len(pats)); print("first patient index with a Condition date difference:", first_cond)
    print("pairs with the same wall time, by (type, c1 offset, c2+ offset):")
    for k, n in sorted(out.items()): print("  ", k, n)
    print("wall-time (date, hour) of the pairs:"); [print("  ", k, n) for k, n in sorted(hours.items())]
    print("unpaired:", len(unpaired)); [print("  ", u) for u in unpaired[:10]]
