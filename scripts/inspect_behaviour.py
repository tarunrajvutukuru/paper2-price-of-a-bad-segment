#!/usr/bin/env python3
"""Print, per converted file, the fields the five behaviour probes are about: Encounter.type codings, Condition category, code system,
clinical and verification status, Procedure status, Observation category and code, Patient identifiers (with use) and links, Linkage items.
Reads first-converter output, raw second-converter output ({"Status","FhirResource"}) or R-stepped output. Usage: inspect_behaviour.py DIR"""
import json, sys, os, glob
def cods(x):
    if not x: return "-"
    if isinstance(x, list): return ";".join(cods(i) for i in x)
    return ",".join(f"{(c.get('system') or 'NONE').replace('http://', '')}|{c.get('code')}" for c in x.get("coding", [])) or "no-coding"
def st(x): return ((x or {}).get("coding") or [{}])[0].get("code") or "-"
for fp in sorted(glob.glob(os.path.join(sys.argv[1], "**", "*.json"), recursive=True)):
    if os.path.basename(fp) == "r_steps.json": continue
    try:
        o = json.load(open(fp))
        if isinstance(o, dict) and "FhirResource" in o: o = o["FhirResource"]; o = json.loads(o) if isinstance(o, str) else o
    except Exception as e: print(os.path.relpath(fp, sys.argv[1]), ":: unreadable", e); continue
    rel = os.path.relpath(fp, sys.argv[1]); out = []
    for e in (o or {}).get("entry", []):
        r = e.get("resource", {}); t = r.get("resourceType")
        if t == "Encounter": out.append(f"Encounter type={cods(r.get('type'))} status={r.get('status')}")
        elif t == "Condition": out.append(f"Condition cat={cods(r.get('category'))} code={cods(r.get('code'))} clin={st(r.get('clinicalStatus'))} ver={st(r.get('verificationStatus'))}")
        elif t == "Procedure": out.append(f"Procedure status={r.get('status')} code={cods(r.get('code'))}")
        elif t == "Observation": out.append(f"Observation cat={cods(r.get('category'))} code={cods(r.get('code'))} status={r.get('status')}")
        elif t == "Patient": out.append(f"Patient ids={[(i.get('value'), i.get('use')) for i in r.get('identifier', [])]} link={[l.get('type') for l in r.get('link', [])]}")
        elif t == "Linkage": out.append(f"Linkage {[(i.get('type'), (i.get('resource') or {}).get('identifier', {}).get('value')) for i in r.get('item', [])]}")
    print(f"{rel} ::", " | ".join(out) if out else "no resource of the probed types")
