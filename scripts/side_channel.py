#!/usr/bin/env python3
"""Stage 4d: clean side channel for exclusion-bearing resources (option D, author decision 2026-12-08; PROTOCOL.md "Stage 4d").
Copies, from the patient's Synthea source bundle into the assembled bundle: Procedure, MedicationRequest, ServiceRequest, DeviceRequest,
Coverage, and Observations whose code is one of the four direct-reference codes the measure reads (45755-6, 98181-1, 71802-3, 71007-9) or is
in the "Frailty Symptom" value set. Nothing else. Every copied resource carries meta.tag {urn:paper2:stage | 4d-side-channel} so the inverse
is exact (delete every resource with that tag). subject/patient references are rewritten to the assembled Patient; encounter references are
rewritten to the assembled Encounter carrying the same visit identifier, or removed when that encounter is not in the bundle (counted).
Identical in every arm; never conditioned on a defect; never modified by the injector."""
import json, copy
TAG = {"system": "urn:paper2:stage", "code": "4d-side-channel"}
LN = "http://loinc.org"; DIRECT_CODES = {(LN, "45755-6"), (LN, "98181-1"), (LN, "71802-3"), (LN, "71007-9")}
TYPES = {"Procedure", "MedicationRequest", "ServiceRequest", "DeviceRequest", "Coverage"}
_frailty_symptom = None
def frailty_symptom_codes(measure_bundle="pkgs/cms165_ecqm-fhir-update-2025.json"):
    global _frailty_symptom
    if _frailty_symptom is None:
        b = json.load(open(measure_bundle)); _frailty_symptom = set()
        for e in b["entry"]:
            r = e["resource"]
            if r["resourceType"] == "ValueSet" and (r.get("title") or r.get("name")) == "Frailty Symptom":
                _frailty_symptom = {(c.get("system"), c.get("code")) for c in r.get("expansion", {}).get("contains", [])}
    return _frailty_symptom
def wanted(r):
    t = r["resourceType"]
    if t in TYPES: return True
    if t == "Observation":
        codes = {(c.get("system"), c.get("code")) for c in r.get("code", {}).get("coding", [])}
        return bool(codes & DIRECT_CODES) or bool(codes & frailty_symptom_codes())
    return False
def apply(assembled, source, diag):
    """assembled: Bundle dict (stage 0 + rule 2 applied). source: Synthea Bundle dict. Returns the bundle with side-channel entries appended."""
    patient = next(e["resource"] for e in assembled["entry"] if e["resource"]["resourceType"] == "Patient")
    enc_by_visit = {}
    for e in assembled["entry"]:
        r = e["resource"]
        if r["resourceType"] == "Encounter":
            for i in r.get("identifier", []):
                if i.get("value"): enc_by_visit[i["value"]] = r["id"]
    added = {}; enc_dropped = 0; out = []
    for e in source.get("entry", []):
        r = e["resource"]
        if not wanted(r): continue
        r = copy.deepcopy(r); r.setdefault("meta", {})["tag"] = [TAG]
        for k in ("subject", "patient", "beneficiary"):
            if k in r: r[k] = {"reference": "Patient/" + patient["id"]}
        if "encounter" in r:
            src_enc = (r["encounter"].get("reference") or "").split("/")[-1].split(":")[-1]
            if src_enc in enc_by_visit: r["encounter"] = {"reference": "Encounter/" + enc_by_visit[src_enc]}
            else: r.pop("encounter"); enc_dropped += 1
        if isinstance(r.get("requester"), dict) and r["requester"].get("display"):
            r["requester"] = {"display": r["requester"]["display"]}  # kept as the source's display text only (us-core-21: requester present for an order); no target
        else: r.pop("requester", None)
        for k in ("performer", "recorder", "asserter", "reasonReference", "basedOn", "partOf", "payor", "context", "location"):
            r.pop(k, None)  # references to resources the assembled bundle does not carry (location added 2026-12-14: conditional Location references)
        out.append({"fullUrl": "urn:uuid:" + r["id"], "resource": r}); added[r["resourceType"]] = added.get(r["resourceType"], 0) + 1
    assembled["entry"].extend(out)
    diag["side_channel_added"] = sum(added.values()); diag["side_channel_by_type"] = added; diag["side_channel_encounter_refs_dropped"] = enc_dropped
    return assembled
def strip(bundle):
    """Inverse of apply: remove every resource tagged as stage 4d."""
    bundle["entry"] = [e for e in bundle["entry"] if not any(t.get("system") == TAG["system"] and t.get("code") == TAG["code"] for t in e["resource"].get("meta", {}).get("tag", []))]
    for e in bundle["entry"]:
        m = e["resource"].get("meta", {})
        if "tag" in m and not m["tag"]: m.pop("tag")
    return bundle
