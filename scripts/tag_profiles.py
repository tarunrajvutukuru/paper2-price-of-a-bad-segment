#!/usr/bin/env python3
"""Stage 4c, profile tagging (R step). Add QI-Core 6 / US Core profile tags to meta.profile from a fixed content table.
Deterministic from resource content plus the QI-Core specification; invertible (drop the tags); applied identically to
Synthea-direct and every round-trip arm. Required because fqm-execution retrieves by profile tag, and its content-based
alternative (--trust-meta-profile false) classifies every Observation as every vital-sign profile (evidence 2026-12-07).
Existing meta.profile entries are kept. Counts per profile are printed for the diagnostics row.
Usage: python3 scripts/tag_profiles.py IN_DIR OUT_DIR   (one bundle per file)  or  IN.json OUT.json
"""
import json, os, sys, glob, collections
QI = "http://hl7.org/fhir/us/qicore/StructureDefinition/"
USC = "http://hl7.org/fhir/us/core/StructureDefinition/"
CC = "http://terminology.hl7.org/CodeSystem/condition-category"
OC = "http://terminology.hl7.org/CodeSystem/observation-category"
VITAL = {"85354-9": USC + "us-core-blood-pressure", "8302-2": USC + "us-core-body-height", "29463-7": USC + "us-core-body-weight",
         "39156-5": USC + "us-core-bmi", "8867-4": USC + "us-core-heart-rate", "9279-1": USC + "us-core-respiratory-rate",
         "8310-5": USC + "us-core-body-temperature", "2708-6": USC + "us-core-pulse-oximetry", "59408-5": USC + "us-core-pulse-oximetry",
         "8287-5": USC + "us-core-head-circumference"}
def codes(cc_list, system=None):
    out = set()
    for cc in cc_list or []:
        for c in cc.get("coding", []):
            if system is None or c.get("system") == system: out.add(c.get("code"))
    return out
def profiles_for(r):
    t = r.get("resourceType")
    if t == "Patient": return [QI + "qicore-patient"]
    if t == "Encounter": return [QI + "qicore-encounter"]
    if t == "Procedure": return [QI + "qicore-procedure"]
    if t == "MedicationRequest": return [QI + "qicore-medicationrequest"]
    if t == "Coverage": return [QI + "qicore-coverage"]
    if t == "ServiceRequest": return [QI + "qicore-servicerequest"]
    if t == "Device": return [QI + "qicore-device"]
    if t == "DeviceRequest": return [QI + "qicore-devicerequest"]
    if t == "Condition":
        cats = codes(r.get("category"), CC); out = []
        if "problem-list-item" in cats: out.append(QI + "qicore-condition-problems-health-concerns")
        if "encounter-diagnosis" in cats: out.append(QI + "qicore-condition-encounter-diagnosis")
        return out  # a Condition with neither category gets no QI-Core tag: not inferred
    if t == "Observation":
        code = (r.get("code", {}).get("coding") or [{}])[0].get("code")
        cats = codes(r.get("category"), OC)
        if code == "85354-9":
            comp = {(c.get("code", {}).get("coding") or [{}])[0].get("code") for c in r.get("component", [])}
            if {"8480-6", "8462-4"} <= comp: return [USC + "us-core-blood-pressure"]
            return []  # a panel without both components is not a US Core BP: not inferred
        if "vital-signs" in cats and code in VITAL: return [VITAL[code]]
        if "survey" in cats: return [QI + "qicore-observation-screening-assessment"]
        if "laboratory" in cats: return [QI + "qicore-observation-lab"]
        if cats: return [QI + "qicore-simple-observation"]
        return []  # an Observation without a category does not meet qicore-simple-observation (category 1..*): not tagged (2026-12-15; the converter writes no category for OBX)
    return []
def tag_bundle(b, counter):
    for e in b.get("entry", []):
        r = e.get("resource", {})
        profs = profiles_for(r)
        if not profs: counter[(r.get("resourceType"), "untagged")] += 1; continue
        meta = r.setdefault("meta", {}); have = meta.setdefault("profile", [])
        for p in profs:
            if p not in have: have.append(p)
            counter[(r.get("resourceType"), p.rsplit("/", 1)[-1])] += 1
    return b
def main():
    src, dst = sys.argv[1], sys.argv[2]; counter = collections.Counter()
    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        files = sorted(glob.glob(os.path.join(src, "*.json")))
        for f in files:
            json.dump(tag_bundle(json.load(open(f)), counter), open(os.path.join(dst, os.path.basename(f)), "w"))
        print(f"tagged {len(files)} bundles -> {dst}")
    else:
        json.dump(tag_bundle(json.load(open(src)), counter), open(dst, "w")); print(f"tagged -> {dst}")
    for (t, p), n in sorted(counter.items()): print(f"  {t:18s} {p:48s} {n}")
if __name__ == "__main__": main()
