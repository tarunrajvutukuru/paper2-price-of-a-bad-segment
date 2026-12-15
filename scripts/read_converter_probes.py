#!/usr/bin/env python3
"""Print, per probe bundle, the resources and fields the probes ask about. Usage: python3 scripts/read_converter_probes.py CONV_DIR"""
import json, sys, glob, os
for fp in sorted(glob.glob(os.path.join(sys.argv[1], "**", "*.json"), recursive=True)):
    b = json.load(open(fp)); print("==", os.path.relpath(fp, sys.argv[1]))
    for e in b.get("entry", []):
        r = e["resource"]; t = r["resourceType"]
        if t in ("Patient", "Encounter", "Organization", "Practitioner", "DiagnosticReport"):
            if t == "Patient":
                print("  Patient extensions:", [x.get("url") for x in r.get("extension", [])])
            continue
        code = r.get("code") or r.get("medicationCodeableConcept") or r.get("type") or {}
        cod = (code.get("coding") or [{}])[0] if isinstance(code, dict) else (code[0].get("coding") or [{}])[0] if code else {}
        extra = {}
        for k in ("status", "performedDateTime", "performedPeriod", "authoredOn", "intent", "effectiveDateTime", "valueCodeableConcept", "valueQuantity", "valueString", "payor", "class"):
            if k in r: extra[k] = r[k] if k not in ("valueCodeableConcept",) else (r[k].get("coding") or [{}])[0]
        print(f"  {t}: code={cod.get('code')} system={cod.get('system')} {json.dumps(extra, default=str)[:300]}")
