#!/usr/bin/env python3
"""Count stage 4c profile tags over a bundle directory: resources by type, tagged, untagged, and tags by profile.
Usage: python3 scripts/count_profile_tags.py BUNDLE_DIR OUT_TXT"""
import json, sys, os, glob, collections
d, out = sys.argv[1:3]; by_type = collections.Counter(); tagged = collections.Counter(); prof = collections.Counter(); n = 0
for f in glob.glob(os.path.join(d, "*.json")):
    n += 1
    for e in json.load(open(f)).get("entry", []):
        r = e["resource"]; t = r["resourceType"]; by_type[t] += 1
        p = r.get("meta", {}).get("profile", [])
        if p: tagged[t] += 1
        for x in p: prof[x.rsplit("/", 1)[-1]] += 1
lines = [f"bundles {n}; resources {sum(by_type.values())}; tagged {sum(tagged.values())}"]
lines += [f"{t}: {c} resources, {tagged[t]} tagged, {c - tagged[t]} untagged" for t, c in by_type.most_common()]
lines += ["profiles:"] + [f"  {k}: {v}" for k, v in prof.most_common()]
open(out, "w").write("\n".join(lines) + "\n"); print("\n".join(lines[:4]))
