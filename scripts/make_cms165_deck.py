#!/usr/bin/env python3
"""Author-authored CMS165FHIR verification deck. NOT a CMS-validated test deck.

CMS posted official FHIR test decks only for CMS2, CMS506, CMS986 and CMS996 (ONC CQM-8399,
Guide for Reading dQM Test Cases). For CMS165FHIR-v1.0.000 no CMS answer key exists, so this
script builds a small deck whose expected population counts are derived by the author from the
measure's published CQL (CMS165FHIRControllingHighBP-1.0.000.cql and its libraries). It verifies
that the engine computes the measure the way the specification reads; it cannot verify that CMS
would produce the same numbers. State this in the protocol and in Limitations.

Each case is one Bundle (type collection) in the same shape as the CMS2 deck: Patient, Encounter(s),
Condition(s), Observation(s), Procedure(s), plus a MeasureReport carrying the expected counts and
the measurement period (2026-01-01 to 2026-12-31). Codes come from the pinned expansions
(manifest ecqm-fhir-update-2025) or from the CQL's direct-reference codes.

Usage: python3 scripts/make_cms165_deck.py  -> writes tests/cms165_deck/<case>/<case>.json
Run:   python3 scripts/run_testcases.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --cases tests/cms165_deck --label cms165_author_deck
"""
import json, os, uuid

PERIOD = ("2026-01-01", "2026-12-31")
QI = "http://hl7.org/fhir/us/qicore/StructureDefinition/"
USC = "http://hl7.org/fhir/us/core/StructureDefinition/"
SCT = "http://snomed.info/sct"
LOINC = "http://loinc.org"
OUT = os.environ.get("DECK_OUT", "tests/cms165_deck")  # DECK_OUT: the clean-clone dry run regenerates into /tmp and compares

# codes verified in pinned expansions / CQL on 2026-12-07
HTN = (SCT, "1201005", "Benign essential hypertension (disorder)")            # Essential Hypertension 1011
OFFICE = (SCT, "185349003", "Encounter for check up (procedure)")               # Office Visit 1001
INPT = (SCT, "32485007", "Hospital admission (procedure)")                       # Encounter Inpatient 307
PREG = (SCT, "102872000", "Pregnancy on oral contraceptive (finding)")           # Pregnancy 378
DIAL = (SCT, "108241001", "Dialysis procedure (procedure)")                      # Dialysis Services 1013
HOSP = (SCT, "305336008", "Admission to hospice (procedure)")                    # Hospice Encounter 1003
PALL = (SCT, "441874000", "Seen by palliative care service (finding)")           # Palliative Care Encounter 1090

def uid(): return str(uuid.uuid4())
def cc(c): return {"coding": [{"system": c[0], "code": c[1], "display": c[2]}]}

def patient(pid, birth):
    return {"resourceType": "Patient", "id": pid, "meta": {"profile": [QI + "qicore-patient"]},
            "extension": [
                {"url": USC + "us-core-race", "extension": [{"url": "ombCategory", "valueCoding": {"system": "urn:oid:2.16.840.1.113883.6.238", "code": "2106-3", "display": "White"}}, {"url": "text", "valueString": "White"}]},
                {"url": USC + "us-core-ethnicity", "extension": [{"url": "ombCategory", "valueCoding": {"system": "urn:oid:2.16.840.1.113883.6.238", "code": "2186-5", "display": "Not Hispanic or Latino"}}, {"url": "text", "valueString": "Not Hispanic or Latino"}]}],
            "identifier": [{"system": "urn:author-deck", "value": pid}], "name": [{"family": "Deck", "given": [pid[:8]]}],
            "gender": "female", "birthDate": birth}

def encounter(pid, code, start, end, cls="AMB", eid=None):
    return {"resourceType": "Encounter", "id": eid or uid(), "meta": {"profile": [QI + "qicore-encounter"]}, "status": "finished",
            "class": {"system": "http://terminology.hl7.org/CodeSystem/v3-ActCode", "code": cls},
            "type": [cc(code)], "subject": {"reference": f"Patient/{pid}"}, "period": {"start": start, "end": end}}

def condition(pid, code, onset, abatement=None):
    c = {"resourceType": "Condition", "id": uid(), "meta": {"profile": [QI + "qicore-condition-problems-health-concerns"]},
         "clinicalStatus": {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-clinical", "code": "active"}]},
         "verificationStatus": {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-ver-status", "code": "confirmed"}]},
         "category": [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-category", "code": "problem-list-item"}]}],
         "code": cc(code), "subject": {"reference": f"Patient/{pid}"}, "onsetDateTime": onset}
    if abatement:
        c["clinicalStatus"]["coding"][0]["code"] = "resolved"; c["abatementDateTime"] = abatement
    return c

def bp_panel(pid, when, sys, dia, enc=None):
    o = {"resourceType": "Observation", "id": uid(), "meta": {"profile": [USC + "us-core-blood-pressure"]}, "status": "final",
         "category": [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/observation-category", "code": "vital-signs"}]}],
         "code": {"coding": [{"system": LOINC, "code": "85354-9", "display": "Blood pressure panel with all children optional"}]},
         "subject": {"reference": f"Patient/{pid}"}, "effectiveDateTime": when,
         "component": [
             {"code": {"coding": [{"system": LOINC, "code": "8480-6", "display": "Systolic blood pressure"}]}, "valueQuantity": {"value": sys, "unit": "mm[Hg]", "system": "http://unitsofmeasure.org", "code": "mm[Hg]"}},
             {"code": {"coding": [{"system": LOINC, "code": "8462-4", "display": "Diastolic blood pressure"}]}, "valueQuantity": {"value": dia, "unit": "mm[Hg]", "system": "http://unitsofmeasure.org", "code": "mm[Hg]"}}]}
    if enc: o["encounter"] = {"reference": f"Encounter/{enc}"}
    return o

def bp_split(pid, when, sys, dia):
    """Two separate vital-sign Observations, as an HL7 v2 OBX-per-value conversion produces. Not a US Core BP panel."""
    def one(code, disp, val):
        return {"resourceType": "Observation", "id": uid(), "status": "final",
                "category": [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/observation-category", "code": "vital-signs"}]}],
                "code": {"coding": [{"system": LOINC, "code": code, "display": disp}]}, "subject": {"reference": f"Patient/{pid}"},
                "effectiveDateTime": when, "valueQuantity": {"value": val, "unit": "mm[Hg]", "system": "http://unitsofmeasure.org", "code": "mm[Hg]"}}
    return [one("8480-6", "Systolic blood pressure", sys), one("8462-4", "Diastolic blood pressure", dia)]

def procedure(pid, code, when):
    return {"resourceType": "Procedure", "id": uid(), "meta": {"profile": [QI + "qicore-procedure"]}, "status": "completed",
            "code": cc(code), "subject": {"reference": f"Patient/{pid}"}, "performedDateTime": when}

def report(pid, ipp, den, dex, num, desc):
    pops = [("initial-population", ipp), ("denominator", den), ("denominator-exclusion", dex), ("numerator", num)]
    return {"resourceType": "MeasureReport", "id": uid(), "meta": {"profile": ["http://hl7.org/fhir/us/cqfmeasures/StructureDefinition/test-case-cqfm"]},
            "extension": [{"url": "http://hl7.org/fhir/us/cqfmeasures/StructureDefinition/cqfm-testCaseDescription", "valueMarkdown": desc}],
            "modifierExtension": [{"url": "http://hl7.org/fhir/us/cqfmeasures/StructureDefinition/cqfm-isTestCase", "valueBoolean": True}],
            "status": "complete", "type": "individual", "measure": "https://madie.cms.gov/Measure/CMS165FHIRControllingHighBP",
            "subject": {"reference": f"Patient/{pid}"}, "period": {"start": PERIOD[0], "end": PERIOD[1]},
            "group": [{"population": [{"code": {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/measure-population", "code": c}]}, "count": n} for c, n in pops]}]}

def T(d): return d + "T09:00:00.000Z"
def T2(d): return d + "T09:15:00.000Z"

def std(pid, birth="1976-03-01", htn_onset="2024-01-01", visit="2026-03-10"):
    """Baseline qualifying patient: age 50 at period end, HTN since 2024, office visit in period."""
    return [patient(pid, birth), condition(pid, HTN, htn_onset), encounter(pid, OFFICE, T(visit), T2(visit))]

CASES = []
def case(name, desc, build, ipp, den, dex, num):
    CASES.append((name, desc, build, ipp, den, dex, num))

case("C01_NUMERPass_controlled", "Age 50, HTN since 2024, office visit, single BP panel 128/78 in period", lambda p: std(p) + [bp_panel(p, T("2026-05-10"), 128, 78)], 1, 1, 0, 1)
case("C02_NUMERFail_bothHigh", "As C01 but BP 150/95", lambda p: std(p) + [bp_panel(p, T("2026-05-10"), 150, 95)], 1, 1, 0, 0)
case("C03_NUMERFail_systolicOnly", "As C01 but BP 145/80: systolic fails, diastolic passes", lambda p: std(p) + [bp_panel(p, T("2026-05-10"), 145, 80)], 1, 1, 0, 0)
case("C04_IPPFail_age17", "Age 17 at period end; everything else qualifies", lambda p: std(p, birth="2009-06-01") + [bp_panel(p, T("2026-05-10"), 128, 78)], 0, 0, 0, 0)
case("C05_IPPFail_age86", "Age 86 at period end; everything else qualifies", lambda p: std(p, birth="1940-06-01") + [bp_panel(p, T("2026-05-10"), 128, 78)], 0, 0, 0, 0)
case("C06_IPPFail_htnOnsetSecondHalf", "HTN onset 2026-09-01, after the first six months of the period", lambda p: std(p, htn_onset="2026-09-01") + [bp_panel(p, T("2026-10-10"), 128, 78)], 0, 0, 0, 0)
case("C07_IPPFail_noQualifyingEncounter", "HTN and controlled BP but no qualifying encounter in period", lambda p: [patient(p, "1976-03-01"), condition(p, HTN, "2024-01-01"), bp_panel(p, T("2026-05-10"), 128, 78)], 0, 0, 0, 0)
case("C08_NUMERPass_mostRecentDayWins", "BP 150/95 in Feb, then 130/80 in Aug: most recent day controls", lambda p: std(p) + [bp_panel(p, T("2026-02-01"), 150, 95), bp_panel(p, T("2026-08-01"), 130, 80)], 1, 1, 0, 1)
case("C09_NUMERPass_lowestSameDay", "Two readings on the most recent day, 150/95 then 135/85: lowest of each component is used", lambda p: std(p) + [bp_panel(p, T("2026-08-01"), 150, 95), bp_panel(p, "2026-08-01T10:00:00.000Z", 135, 85)], 1, 1, 0, 1)
def c10(p):
    eid = uid()
    return std(p) + [bp_panel(p, T("2026-02-01"), 150, 95), encounter(p, INPT, T("2026-08-01"), "2026-08-03T12:00:00.000Z", cls="IMP", eid=eid), bp_panel(p, T("2026-08-01"), 130, 80, enc=eid)]
case("C10_NUMERFail_inpatientDayBPIgnored", "Controlled BP taken on an inpatient day is disqualified; the earlier 150/95 office reading governs", c10, 1, 1, 0, 0)
case("C11_DENEXPass_pregnancy", "Pregnancy diagnosis active in period; BP controlled but patient is excluded", lambda p: std(p) + [condition(p, PREG, "2026-04-01"), bp_panel(p, T("2026-05-10"), 128, 78)], 1, 1, 1, 0)
case("C12_DENEXPass_dialysis", "Dialysis procedure completed before period end", lambda p: std(p) + [procedure(p, DIAL, T("2025-11-15")), bp_panel(p, T("2026-05-10"), 128, 78)], 1, 1, 1, 0)
case("C13_DENEXPass_hospiceEncounter", "Hospice encounter overlapping the period", lambda p: std(p) + [encounter(p, HOSP, T("2026-06-01"), T2("2026-06-01")), bp_panel(p, T("2026-05-10"), 128, 78)], 1, 1, 1, 0)
case("C14_DENEXPass_palliativeEncounter", "Palliative care encounter overlapping the period", lambda p: std(p) + [encounter(p, PALL, T("2026-06-01"), T2("2026-06-01")), bp_panel(p, T("2026-05-10"), 128, 78)], 1, 1, 1, 0)
case("C15_NUMERFail_splitObservations", "STRUCTURE CASE: controlled 130/80 delivered as two separate Observations (8480-6 and 8462-4), no US Core BP panel. The measure reads only the panel form, so numerator is expected 0", lambda p: std(p) + bp_split(p, T("2026-05-10"), 130, 80), 1, 1, 0, 0)
case("C16_NUMERFail_noBP", "Qualifying patient with no blood pressure at all in period", lambda p: std(p), 1, 1, 0, 0)

def main():
    os.makedirs(OUT, exist_ok=True)
    index = ["# CMS165FHIR author-authored verification deck", "", "Expected counts derived by the author from CMS165FHIRControllingHighBP-1.0.000.cql. Not CMS-validated.", "",
             "| case | IPP | DEN | DENEX | NUM | description |", "| --- | --- | --- | --- | --- | --- |"]
    for name, desc, build, ipp, den, dex, num in CASES:
        pid = str(uuid.uuid5(uuid.NAMESPACE_URL, "cms165-deck/" + name))
        resources = build(pid) + [report(pid, ipp, den, dex, num, desc)]
        bundle = {"resourceType": "Bundle", "id": uid(), "type": "collection",
                  "entry": [{"fullUrl": f"urn:uuid:{r['id']}", "resource": r} for r in resources]}
        d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
        json.dump(bundle, open(os.path.join(d, name + ".json"), "w"), indent=1)
        index.append(f"| {name} | {ipp} | {den} | {dex} | {num} | {desc} |")
    open(os.path.join(OUT, "README.md"), "w").write("\n".join(index) + "\n")
    print(f"wrote {len(CASES)} cases to {OUT}/")

if __name__ == "__main__":
    main()
