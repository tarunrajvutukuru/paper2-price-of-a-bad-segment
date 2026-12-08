#!/usr/bin/env python3
"""Stage 4b, profile normalization: assemble US Core blood-pressure panels.

The converter emits one Observation per OBX. CMS165 reads blood pressure only as a US Core BP panel
(code 85354-9 with systolic 8480-6 and diastolic 8462-4 as components). This step pairs a systolic and
a diastolic Observation that share subject, effective time and (when present) encounter, and ADDS one panel
Observation whose hasMember points at the two originals. The originals are retained unchanged (decision 2026-12-08,
option A: the step is exactly invertible by deleting what it created; scripts/invert_normalization.py). Unpaired readings
are left as they are and counted. Deterministic; applied identically to every arm; counts written as diagnostics.

Usage: python3 scripts/normalize_bp.py IN_BUNDLE.json OUT_BUNDLE.json  (prints a one-line diagnostic)
"""
import json, sys, uuid
LOINC = "http://loinc.org"
def code_of(r): return (r.get("code", {}).get("coding") or [{}])[0].get("code")
def key(r): return (r.get("subject", {}).get("reference"), r.get("effectiveDateTime"), r.get("encounter", {}).get("reference"))
def main(src, dst):
    b = json.load(open(src)); entries = b.get("entry", [])
    sys_by, dia_by = {}, {}
    for e in entries:
        r = e["resource"]
        if r.get("resourceType") == "Observation" and r.get("valueQuantity") is not None:
            c = code_of(r)
            if c == "8480-6": sys_by.setdefault(key(r), []).append(e)
            elif c == "8462-4": dia_by.setdefault(key(r), []).append(e)
    paired, used = [], set()
    for k, ss in sys_by.items():
        ds = dia_by.get(k, [])
        for s_e, d_e in zip(ss, ds):
            s, d = s_e["resource"], d_e["resource"]
            panel = {"resourceType": "Observation", "id": str(uuid.uuid5(uuid.NAMESPACE_URL, "bp/" + s["id"] + "/" + d["id"])),
                     "meta": {"profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-blood-pressure"]},
                     "status": s.get("status", "final"),
                     "category": [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/observation-category", "code": "vital-signs"}]}],
                     "code": {"coding": [{"system": LOINC, "code": "85354-9", "display": "Blood pressure panel with all children optional"}]},
                     "subject": s["subject"], "effectiveDateTime": s["effectiveDateTime"],
                     "component": [{"code": {"coding": [{"system": LOINC, "code": "8480-6", "display": "Systolic blood pressure"}]}, "valueQuantity": s["valueQuantity"]},
                                   {"code": {"coding": [{"system": LOINC, "code": "8462-4", "display": "Diastolic blood pressure"}]}, "valueQuantity": d["valueQuantity"]}]}
            if "encounter" in s: panel["encounter"] = s["encounter"]
            panel["hasMember"] = [{"reference": "Observation/" + s["id"]}, {"reference": "Observation/" + d["id"]}]
            paired.append({"fullUrl": "urn:uuid:" + panel["id"], "resource": panel}); used.add(id(s_e)); used.add(id(d_e))
    out = entries + paired  # originals retained
    unpaired = sum(len(v) for v in sys_by.values()) + sum(len(v) for v in dia_by.values()) - 2 * len(paired)
    b["entry"] = out; json.dump(b, open(dst, "w"))
    print(f"normalize_bp: panels={len(paired)} unpaired_readings={unpaired} -> {dst}")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
