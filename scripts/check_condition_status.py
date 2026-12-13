#!/usr/bin/env python3
"""Engine check (2026-12-12; corrected 2026-12-13: edits every Condition in the Diabetes value set, the first version missed a retinopathy Condition and proved nothing): what CMS122's IPP needs from a diabetes Condition. From one direct-IPP patient's tagged bundle, build
variants and score each with fqm-execution: v0 as is; v1 clinicalStatus removed (the converter's DG1 Condition); v2 category and
profile changed to problem-list-item / qicore-condition-problems-health-concerns (the converter's PRB Condition); v3 both
categories and both profiles with status kept (receiver rule 3 candidate). Prints IPP per variant. Nothing inferred: the engine says.
Usage: python3 scripts/check_condition_status.py BUNDLE MEASURE_BUNDLE OUT_DIR"""
import json, sys, os, copy, subprocess, glob
bundle, mb, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
QI = "http://hl7.org/fhir/us/qicore/StructureDefinition/"
def vs_codes(mbundle, title):
    for e in json.load(open(mbundle)).get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "ValueSet" and (r.get("title") or r.get("name")) == title:
            return {c["code"] for c in r.get("expansion", {}).get("contains", [])}
    raise SystemExit("value set not found: " + title)
DM = vs_codes(mb, "Diabetes")  # every code of the measure's Diabetes value set as expanded under the pinned manifest (retinopathy codes included)
def is_dm(r): return r["resourceType"] == "Condition" and any(c.get("code") in DM for c in r.get("code", {}).get("coding", []))
def variant(name, fn):
    b = copy.deepcopy(json.load(open(bundle))); n = 0
    for e in b["entry"]:
        r = e["resource"]
        if is_dm(r): fn(r); n += 1
    d = os.path.join(out, name); os.makedirs(d, exist_ok=True); fp = os.path.join(d, "p.json"); json.dump(b, open(fp, "w"))
    o = os.path.join(out, name + ".report.json")
    subprocess.run(["fqm-execution", "reports", "-m", mb, "-p", fp, "-s", "2026-01-01", "-e", "2026-12-31", "-o", o], capture_output=True)
    ipp = None
    def walk(x):
        nonlocal ipp
        if isinstance(x, dict):
            if x.get("resourceType") == "MeasureReport":
                for g in x.get("group", []):
                    for p in g.get("population", []):
                        if p.get("code", {}).get("coding", [{}])[0].get("code") == "initial-population": ipp = p.get("count")
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(json.load(open(o)))
    print(f"{name}: diabetes Conditions edited {n}; IPP {ipp}")
def v1(r): r.pop("clinicalStatus", None)
def v2(r):
    r["category"] = [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-category", "code": "problem-list-item"}]}]
    r["meta"]["profile"] = [QI + "qicore-condition-problems-health-concerns"]
def v3(r):
    r["category"] = [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-category", "code": "problem-list-item"}]},
                     {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-category", "code": "encounter-diagnosis"}]}]
    r["meta"]["profile"] = [QI + "qicore-condition-problems-health-concerns", QI + "qicore-condition-encounter-diagnosis"]
variant("v0_as_is", lambda r: None); variant("v1_no_clinicalStatus", v1); variant("v2_problem_list_only", v2); variant("v3_both_categories", v3)
