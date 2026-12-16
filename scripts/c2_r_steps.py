#!/usr/bin/env python3
"""R steps for the second converter arm (c2): the minimum representation steps that let the unchanged receiver read
microsoft/FHIR-Converter output. Specified from the clean stream and probes only (PROTOCOL.md, H5). Each step counted.
Usage: python3 scripts/c2_r_steps.py C2_OUT_ROOT MSG_ROOT CONV_OUT_ROOT
  C2_OUT_ROOT: <type>/<patient>_<msg>.json as written by the CLI (wrapper {"Status","FhirResource"})
  MSG_ROOT:    pkgs/v2/<SRC>/<ARM> (patient folders of .hl7); messages with no converted output get <msg>.error.txt
  CONV_OUT_ROOT: written as <patient>/<msg>.json, one Bundle per message (the layout assemble_patient.py reads)
Steps: R1 unwrap, drop MessageHeader and Provenance entries and the batch 'request' field; R2 Observation.encounter from the
bundle's Encounter when absent; R3 Condition referenced from Encounter.diagnosis (DG1 origin): encounter set and category
encounter-diagnosis added when absent (the base specification's DG1 default, which the first converter writes); R4 Encounter.type
coding system equal to the converter's placeholder (http://example.com/v2-to-fhir-converter/CodeSystem/...) removed so that
receiver rule 2 restores PV1-4.3 from the delivered message exactly as for the first converter; R5 no-template messages recorded;
R6 Encounter.status in-progress with a period end present (PV1-45 delivered) set to finished, as the first converter writes it: the shipped
Encounter partial sets status from the message type (registration = in progress), not from the discharge time;
R7 Observation from an ORU^R01 message with no category given category laboratory, as the first converter writes for every OBX in an
ORU, so that stage 4c tags the laboratory profile in both arms (it tags only when a category is present)."""
import json, os, sys, glob, collections
c2_root, msg_root, out_root = sys.argv[1:4]
PLACEHOLDER = "http://example.com/v2-to-fhir-converter/CodeSystem/"
n = collections.Counter()
converted = {}
for f in glob.glob(os.path.join(c2_root, "*", "*.json")):
    base = os.path.basename(f)[:-5]; patient, msg = base.split("_", 1)
    j = json.load(open(f)); b = j.get("FhirResource", j); n["files"] += 1
    if j.get("Status") not in (None, "OK"): n["status_not_ok"] += 1
    entries = []
    for e in b.get("entry", []):
        r = e["resource"]
        if r["resourceType"] in ("MessageHeader", "Provenance"): n["r1_dropped_" + r["resourceType"]] += 1; continue
        e.pop("request", None); entries.append(e)
    encs = [e["resource"] for e in entries if e["resource"]["resourceType"] == "Encounter"]
    enc_ref = "Encounter/" + encs[0]["id"] if len(encs) == 1 else None
    dg1_conds = {d["condition"]["reference"] for enc in encs for d in enc.get("diagnosis", []) if d.get("condition", {}).get("reference")}
    for e in entries:
        r = e["resource"]; t = r["resourceType"]
        if t == "Observation" and not r.get("encounter") and enc_ref: r["encounter"] = {"reference": enc_ref}; n["r2_observation_encounter"] += 1
        if t == "Observation" and msg.lower().endswith("oru_r01") and not r.get("category"):
            r["category"] = [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/observation-category", "code": "laboratory", "display": "Laboratory"}]}]; n["r7_observation_category"] += 1
        if t == "Condition" and ("Condition/" + r["id"]) in dg1_conds:
            if not r.get("encounter") and enc_ref: r["encounter"] = {"reference": enc_ref}; n["r3_dg1_encounter"] += 1
            cats = [c.get("code") for cat in r.get("category", []) for c in cat.get("coding", [])]
            if "encounter-diagnosis" not in cats:
                r.setdefault("category", []).append({"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-category", "code": "encounter-diagnosis", "display": "Encounter Diagnosis"}], "text": "Encounter Diagnosis"}); n["r3_dg1_category"] += 1
        if t == "Encounter":
            if r.get("status") == "in-progress" and r.get("period", {}).get("end"): r["status"] = "finished"; n["r6_status_finished"] += 1
            for ty in r.get("type", []):
                for c in ty.get("coding", []):
                    if str(c.get("system", "")).startswith(PLACEHOLDER): c.pop("system"); n["r4_type_system_cleared"] += 1
    b = {"resourceType": "Bundle", "type": "collection", "entry": entries}
    d = os.path.join(out_root, patient); os.makedirs(d, exist_ok=True)
    json.dump(b, open(os.path.join(d, msg + ".json"), "w"), indent=1); converted.setdefault(patient, set()).add(msg)
for pd in glob.glob(os.path.join(msg_root, "*")):
    if not os.path.isdir(pd): continue
    patient = os.path.basename(pd); d = os.path.join(out_root, patient); os.makedirs(d, exist_ok=True)
    for m in glob.glob(os.path.join(pd, "*.hl7")):
        msg = os.path.basename(m)[:-4]; n["messages"] += 1
        if msg not in converted.get(patient, set()):
            open(os.path.join(d, msg + ".error.txt"), "w").write("no converted output (no root template for this message type in this arm)\n"); n["r5_no_template"] += 1
json.dump(dict(n), open(os.path.join(out_root, "r_steps.json"), "w"), indent=1); print(json.dumps(dict(n), sort_keys=True))
