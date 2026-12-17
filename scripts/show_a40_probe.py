#!/usr/bin/env python3
"""Print, per output file of the A40 probe, every resource type, every Patient identifier (value, use) and Patient.link, and every
Linkage item. Usage: python3 scripts/show_a40_probe.py OUT_DIR"""
import json, sys, glob, os
for fp in sorted(glob.glob(os.path.join(sys.argv[1], "**", "*.json"), recursive=True)):
    o = json.load(open(fp))
    if isinstance(o, dict) and "FhirResource" in o: o = o["FhirResource"]; o = json.loads(o) if isinstance(o, str) else o
    rs = [e["resource"] for e in o.get("entry", [])] if isinstance(o, dict) and "entry" in o else []
    print("==", os.path.relpath(fp, sys.argv[1]), "types:", ",".join(sorted({r["resourceType"] for r in rs})))
    for r in rs:
        if r["resourceType"] == "Patient":
            print("   Patient ids:", [(i.get("value"), i.get("use")) for i in r.get("identifier", [])], "link:", [(l.get("type"), (l.get("other") or {}).get("reference") or (l.get("other") or {}).get("identifier")) for l in r.get("link", [])])
        if r["resourceType"] == "Linkage":
            print("   Linkage:", [(it.get("type"), (it.get("resource") or {}).get("identifier", {}).get("value")) for it in r.get("item", [])])
