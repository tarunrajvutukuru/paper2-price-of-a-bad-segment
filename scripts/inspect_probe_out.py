#!/usr/bin/env python3
"""Print what the converter made of each probe: per output bundle, every resource with its codings (system|code), status, dates and the
fields the leads are about. Usage: python3 scripts/inspect_probe_out.py OUT_DIR"""
import json, sys, glob, os
def codings(cc):
    if not cc: return "-"
    if isinstance(cc, list): return "; ".join(codings(c) for c in cc)
    return ",".join(f"{c.get('system')}|{c.get('code')}" for c in cc.get("coding", [])) or cc.get("text", "-")
for fp in sorted(glob.glob(os.path.join(sys.argv[1], "**", "*.json"), recursive=True)):
    print("===", os.path.relpath(fp, sys.argv[1]))
    try: b = json.load(open(fp))
    except Exception as e: print("  unreadable:", e); continue
    for e in b.get("entry", []):
        r = e["resource"]; t = r["resourceType"]
        if t in ("Organization", "Practitioner", "Bundle"): continue
        line = f"  {t}"
        if "code" in r: line += f" code={codings(r['code'])}"
        if "medicationCodeableConcept" in r: line += f" med={codings(r['medicationCodeableConcept'])}"
        if "type" in r and t in ("Encounter", "Coverage"): line += f" type={codings(r['type'])}"
        if "class" in r and t == "Encounter": line += f" class={r['class'].get('system')}|{r['class'].get('code')}"
        if t == "Encounter" and r.get("hospitalization", {}).get("dischargeDisposition"): line += f" disposition={codings(r['hospitalization']['dischargeDisposition'])}"
        for k in ("status", "intent", "performedDateTime", "authoredOn", "effectiveDateTime", "onsetDateTime", "occurrenceDateTime"):
            if k in r: line += f" {k}={r[k]}"
        if "performedPeriod" in r: line += f" performedPeriod={r['performedPeriod']}"
        if "dispenseRequest" in r: line += f" dispenseRequest={r['dispenseRequest']}"
        if "valueCodeableConcept" in r: line += f" value={codings(r['valueCodeableConcept'])}"
        if "valueQuantity" in r: line += f" value={r['valueQuantity'].get('value')} {r['valueQuantity'].get('unit')}"
        if "valueString" in r: line += f" valueString={r['valueString']!r}"
        if t == "Patient":
            line += " extensions=" + ",".join(x.get("url", "").split("/")[-1] for x in r.get("extension", [])) or "none"
        print(line)
