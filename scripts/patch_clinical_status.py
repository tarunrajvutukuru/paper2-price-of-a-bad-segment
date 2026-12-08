#!/usr/bin/env python3
"""Probe control P3 only (not a pipeline stage): add clinicalStatus=active to every Condition lacking one. Usage: IN OUT"""
import json, sys
b=json.load(open(sys.argv[1])); n=0
for e in b["entry"]:
    r=e["resource"]
    if r.get("resourceType")=="Condition" and not r.get("clinicalStatus"):
        r["clinicalStatus"]={"coding":[{"system":"http://terminology.hl7.org/CodeSystem/condition-clinical","code":"active"}]}; n+=1
json.dump(b,open(sys.argv[2],"w")); print(f"patched {n} condition(s)")
