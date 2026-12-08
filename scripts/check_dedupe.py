#!/usr/bin/env python3
"""Acceptance item 7: encounter dedupe correctness. For every patient folder of raw converter output, group Encounters by their
first identifier value (visit number, as scripts/assemble_patient.py does) and check that every member of a multi-member group
agrees on period.start, period.end, class and type code. Expectation: zero disagreeing groups.
Usage: python3 scripts/check_dedupe.py CONV_DIR  (pkgs/v2conv/<label>/<arm>)"""
import json, sys, glob, os, collections
conv = sys.argv[1]
groups = singles = disagree = patients = 0; bad = []
for pdir in sorted(glob.glob(os.path.join(conv, "*/"))):
    patients += 1; by_visit = collections.defaultdict(list)
    for fp in glob.glob(os.path.join(pdir, "*.json")):
        for e in json.load(open(fp)).get("entry", []):
            r = e["resource"]
            if r["resourceType"] != "Encounter": continue
            vis = next((i.get("value") for i in r.get("identifier", []) if i.get("value")), None)
            key = (r.get("period", {}).get("start"), r.get("period", {}).get("end"), r.get("class", {}).get("code"),
                   tuple(sorted(c.get("code") for t in r.get("type", []) for c in t.get("coding", []))))
            by_visit[vis].append((os.path.basename(fp), key))
    for vis, members in by_visit.items():
        if len(members) == 1: singles += 1; continue
        groups += 1
        if len({k for _, k in members}) > 1: disagree += 1; bad.append((os.path.basename(pdir.rstrip("/")), vis, members[:3]))
print(f"patients {patients}; single-encounter visits {singles}; multi-member visit groups {groups}; disagreeing groups {disagree}")
print("RESULT:", "PASS" if disagree == 0 else "FAIL")
for b in bad[:10]: print("  ", b)
