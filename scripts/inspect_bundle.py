#!/usr/bin/env python3
"""Print the shape of a converted FHIR bundle: resource types, Observation codes/values/components, Encounter class/period, Condition code/onset."""
import json, sys
for path in sys.argv[1:]:
    b = json.load(open(path)); print("==", path)
    for e in b.get("entry", []):
        r = e["resource"]; t = r["resourceType"]
        if t == "Observation":
            code = r.get("code", {}).get("coding", [{}])[0].get("code")
            comps = [(c["code"]["coding"][0]["code"], c.get("valueQuantity", {}).get("value")) for c in r.get("component", [])]
            print(f"  Observation code={code} value={r.get('valueQuantity', {}).get('value')} unit={r.get('valueQuantity', {}).get('unit')} components={comps} effective={r.get('effectiveDateTime')} status={r.get('status')} profile={r.get('meta', {}).get('profile')}")
        elif t == "Encounter":
            print(f"  Encounter class={r.get('class', {}).get('code')} type={[c.get('coding', [{}])[0].get('code') for c in r.get('type', [])]} period={r.get('period')} status={r.get('status')}")
        elif t == "Condition":
            print(f"  Condition code={r.get('code', {}).get('coding', [{}])[0].get('code')} system={r.get('code', {}).get('coding', [{}])[0].get('system')} onset={r.get('onsetDateTime')} clinical={r.get('clinicalStatus', {}).get('coding', [{}])[0].get('code')} verification={r.get('verificationStatus', {}).get('coding', [{}])[0].get('code')} category={[c.get('coding', [{}])[0].get('code') for c in r.get('category', [])]}")
        elif t == "Patient":
            print(f"  Patient birthDate={r.get('birthDate')} gender={r.get('gender')} ids={[i.get('value') for i in r.get('identifier', [])]}")
        else:
            print(f"  {t}")
