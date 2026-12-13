#!/usr/bin/env python3
"""Reads the session 10 probe output: per variant, the code systems written for Observation.code, Encounter.type and Condition.code;
for the two-zone conversions, Observation.effectiveDateTime and Encounter.period.start side by side. Usage: python3 scripts/inspect_probe3.py CONV_ROOT MRN"""
import json, sys, glob, os, collections
root, mrn = sys.argv[1:3]
def systems(conv_dir):
    c = collections.Counter()
    for f in glob.glob(os.path.join(conv_dir, mrn, "*.json")):
        for e in json.load(open(f)).get("entry", []):
            r = e["resource"]; t = r["resourceType"]
            if t == "Observation": c[("Observation.code", (r.get("code", {}).get("coding") or [{}])[0].get("system"))] += 1
            if t == "Encounter":
                for ty in r.get("type", []): c[("Encounter.type", (ty.get("coding") or [{}])[0].get("system"))] += 1
            if t == "Condition": c[("Condition.code", (r.get("code", {}).get("coding") or [{}])[0].get("system"))] += 1
    return c
for v in sorted(os.listdir(root)):
    if v.startswith("zone"): continue
    print(v, dict(systems(os.path.join(root, v))))
def times(conv_dir):
    out = {}
    for f in sorted(glob.glob(os.path.join(conv_dir, mrn, "*.json"))):
        for e in json.load(open(f)).get("entry", []):
            r = e["resource"]
            if r["resourceType"] == "Observation" and r.get("effectiveDateTime"): out.setdefault(os.path.basename(f), []).append(("obs", r["effectiveDateTime"]))
            if r["resourceType"] == "Encounter" and r.get("period", {}).get("start"): out.setdefault(os.path.basename(f), []).append(("enc", r["period"]["start"]))
    return out
ny, la = times(os.path.join(root, "zone_NY")), times(os.path.join(root, "zone_LA"))
n = 0
for f in sorted(set(ny) | set(la)):
    for (k1, a), (k2, b) in zip(ny.get(f, []), la.get(f, [])):
        if n < 8: print(f"{f}: {k1} NY {a}  LA {b}  same UTC day: {a[:10] == b[:10] if len(a) > 19 else '?'}")
        n += 1
print("pairs compared", n)
