#!/usr/bin/env python3
"""Trim Synthea FHIR bundles to the resource types the two measures read. Deterministic; same filter for every arm.
Keeps: Patient, Encounter, Condition, Observation, Procedure, MedicationRequest, Coverage, ServiceRequest, Device/DeviceRequest.
Drops: Claim, ExplanationOfBenefit, DocumentReference, DiagnosticReport, CarePlan, CareTeam, Provenance, Immunization, SupplyDelivery, Medication, MedicationAdministration, AllergyIntolerance, ImagingStudy.
Usage: python3 scripts/trim_bundles.py IN_DIR OUT_DIR [--limit N]
Writes one trimmed bundle per patient (same file name) and prints counts."""
import json, os, sys, glob
KEEP = {"Patient","Encounter","Condition","Observation","Procedure","MedicationRequest","Coverage","ServiceRequest","Device","DeviceRequest"}
def main():
    src, dst = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[sys.argv.index("--limit")+1]) if "--limit" in sys.argv else 0
    os.makedirs(dst, exist_ok=True)
    files = sorted(f for f in glob.glob(os.path.join(src, "*.json")) if not os.path.basename(f).startswith(("hospital","practitioner")))
    if limit: files = files[:limit]
    n_in = n_out = 0
    for f in files:
        b = json.load(open(f))
        ents = [e for e in b.get("entry", []) if e.get("resource", {}).get("resourceType") in KEEP]
        n_in += len(b.get("entry", [])); n_out += len(ents)
        b["entry"] = ents
        json.dump(b, open(os.path.join(dst, os.path.basename(f)), "w"))
    print(f"trimmed {len(files)} bundles: {n_in} -> {n_out} resources; out {dst}")
if __name__ == "__main__": main()
