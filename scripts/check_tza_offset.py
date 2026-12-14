#!/usr/bin/env python3
"""Probe: does the converter honour an explicit UTC offset in a DTM (TZa sub-form a), or apply the zone argument regardless?
Usage: python3 scripts/check_tza_offset.py INJ_DIR CONV_DIR   (INJ_DIR from inject.py --cls TZa, CONV_DIR its conversion under America/New_York)
Reads the manifest's edited files, finds the converted timestamps, and counts offsets in edited vs unedited files."""
import csv, sys, os, re, glob, collections
inj, conv = sys.argv[1:3]
edited = {r["file"] for r in csv.DictReader(open(os.path.join(inj, "manifest.csv")))}
off = collections.Counter(); n = collections.Counter()
for f in glob.glob(os.path.join(conv, "*", "*.json")):
    rel = os.path.relpath(f, conv)[:-5] + ".hl7"; g = "edited" if rel in edited else "unedited"; n[g] += 1
    for m in set(re.findall(r'"(?:effectiveDateTime|start|end)": "\d{4}-\d\d-\d\dT[\d:.]+([+-]\d\d:\d\d)"', open(f).read())): off[(g, m)] += 1
print("converted files:", dict(n)); print("files by (group, offset):", {f"{g} {o}": c for (g, o), c in sorted(off.items())})
hon = any(g == "edited" and o == "-08:00" for (g, o) in off)
print("RESULT:", "explicit offset HONOURED (-08:00 appears in edited files)" if hon else "explicit offset IGNORED (edited files carry only the zone's offset)")
