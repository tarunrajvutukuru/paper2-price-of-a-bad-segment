#!/usr/bin/env python3
"""Gate 2: independent re-implementation of the CMS165FHIR v1.0.000 populations, written from the measure's published specification text
(pkgs/cms165/CMS165FHIR-v1.0.000-FHIR.html population criteria and the Status / QICoreCommon helper definitions it cites), run over the same
tagged Synthea bundles the engine scored (pkgs/synthea/tag_all), with value-set membership from the expanded bundle
(pkgs/cms165_ecqm-fhir-update-2025.json). No CQL engine involved. Expectation: IPP 2513, DENEX 245, NUM 1470.
Conventions matched to the engine: measurement period evaluated in UTC (verified 2026-12-08); "day of" comparisons on the UTC date.
Usage: python3 scripts/reimpl_cms165.py SRC_DIR MEASURE_BUNDLE OUT_CSV"""
import json, sys, glob, os, csv, datetime as dt, collections
src, mb_path, out_csv = sys.argv[1], sys.argv[2], sys.argv[3]
MP_START = dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc); MP_END = dt.datetime(2026, 12, 31, 23, 59, 59, 999000, tzinfo=dt.timezone.utc)
H1_END = dt.datetime(2026, 7, 1, tzinfo=dt.timezone.utc)          # start of MP + 6 months, exclusive
YEAR_BEFORE = dt.datetime(2025, 1, 1, tzinfo=dt.timezone.utc)
D0, D1 = MP_START.date(), MP_END.date()
# value sets by title
mb = json.load(open(mb_path)); VS = {}
for e in mb["entry"]:
    r = e["resource"]
    if r["resourceType"] == "ValueSet":
        VS[r.get("title") or r.get("name")] = {(c.get("system"), c.get("code")) for c in r.get("expansion", {}).get("contains", [])}
def vs(*names):
    out = set()
    for n in names:
        k = next((t for t in VS if t == n), None) or next((t for t in VS if t and t.lower() == n.lower()), None)
        if k is None: raise SystemExit(f"value set not found: {n}")
        out |= VS[k]
    return out
QUAL_ENC = vs("Office Visit", "Annual Wellness Visit", "Preventive Care Services Established Office Visit, 18 and Up",
              "Preventive Care Services Initial Office Visit, 18 and Up", "Home Healthcare Services", "Virtual Encounter", "Telephone Visits")
HTN = vs("Essential Hypertension"); PREG_RENAL = vs("Pregnancy", "End Stage Renal Disease", "Kidney Transplant Recipient", "Chronic Kidney Disease, Stage 5")
ESRD_PROC = vs("Dialysis Services", "Kidney Transplant"); ESRD_ENC = vs("ESRD Monthly Outpatient Services")
INPATIENT = vs("Encounter Inpatient"); ED = vs("Emergency Department Evaluation and Management Visit")
HOSPICE_ENC = vs("Hospice Encounter"); HOSPICE_SR = vs("Hospice Care Ambulatory"); HOSPICE_DX = vs("Hospice Diagnosis")
LN = "http://loinc.org"
# direct-reference codes declared in the CQL (not value sets): Hospice care [MDS] 45755-6, Medical equipment used 98181-1, Housing status 71802-3, FACIT-Pal 71007-9
HOSPICE_MDS = {(LN, "45755-6")}; FRAILTY_DEV = vs("Frailty Device"); EQUIP_USED = {(LN, "98181-1")}
FRAILTY_DX = vs("Frailty Diagnosis"); FRAILTY_ENC = vs("Frailty Encounter"); FRAILTY_SYM = vs("Frailty Symptom")
ADV_ILL = vs("Advanced Illness"); DEMENTIA_MED = vs("Dementia Medications"); HOUSING = {(LN, "71802-3")}
PALL_ASSESS = {(LN, "71007-9")}
PALL_DX = vs("Palliative Care Diagnosis"); PALL_ENC = vs("Palliative Care Encounter"); PALL_PROC = vs("Palliative Care Intervention")
SCT = "http://snomed.info/sct"
HOSPICE_DISPO = {(SCT, "428361000124107"), (SCT, "428371000124100")}  # discharge to home / healthcare facility for hospice care
YES = (SCT, "373066001"); NURSING_HOME = (SCT, "160734000")           # "Yes (qualifier value)"; "Lives in nursing home (finding)"
ACUTE_CLASS = {"EMER", "IMP", "ACUTE", "NONAC", "PRENC", "SS"}
def ts(s):
    if not s: return None
    if len(s) == 10: return dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc)
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(dt.timezone.utc)
def codes(cc): return {(c.get("system"), c.get("code")) for c in (cc or {}).get("coding", [])}
def anyin(cc, S): return bool(codes(cc) & S)
def profiles(r): return set(r.get("meta", {}).get("profile", []))
def prevalence(c):
    """QICoreCommon prevalenceInterval: active/recurrence/relapse -> [onset, abatement or +inf]; else null abatement -> unknown (never overlaps)."""
    onset = ts(c.get("onsetDateTime")); abat = ts(c.get("abatementDateTime"))
    if onset is None: return None
    status = {x.get("code") for x in c.get("clinicalStatus", {}).get("coding", [])}
    if status & {"active", "recurrence", "relapse"}: return (onset, abat or dt.datetime.max.replace(tzinfo=dt.timezone.utc))
    if abat is None: return None
    return (onset, abat)
def verified(c):
    v = {x.get("code") for x in c.get("verificationStatus", {}).get("coding", [])}
    return not v or v & {"confirmed", "unconfirmed", "provisional", "differential"}
def overlaps(iv, lo, hi): return iv is not None and iv[0] <= hi and iv[1] >= lo
def during_day(t, lo_d=D0, hi_d=D1): return t is not None and lo_d <= t.date() <= hi_d
def period_during_mp_days(p):
    s, e = ts(p.get("start")), ts(p.get("end")); return s is not None and e is not None and during_day(s) and during_day(e)
def period_overlaps_mp_days(p):
    s, e = ts(p.get("start")), ts(p.get("end"))
    return s is not None and s.date() <= D1 and (e is None or e.date() >= D0)
def age_at_end(birth):
    b = dt.date.fromisoformat(birth); y = D1.year - b.year - ((D1.month, D1.day) < (b.month, b.day)); return y
totals = collections.Counter(); rows = []
for fp in sorted(glob.glob(os.path.join(src, "*.json"))):
    b = json.load(open(fp)); pat = None; R = collections.defaultdict(list)
    for e in b.get("entry", []):
        r = e["resource"]; R[r["resourceType"]].append(r)
        if r["resourceType"] == "Patient": pat = r
    if not pat or not pat.get("birthDate"): continue
    age = age_at_end(pat["birthDate"])
    enc_by_id = {x["id"]: x for x in R["Encounter"]}
    finished = [x for x in R["Encounter"] if x.get("status") == "finished"]
    def enc_in(S): return [x for x in finished if any(anyin(t, S) for t in x.get("type", []))]
    conds = [c for c in R["Condition"] if verified(c)]
    # IPP
    htn = any(overlaps(prevalence(c), MP_START, H1_END - dt.timedelta(microseconds=1)) for c in conds if anyin(c.get("code"), HTN))
    qual_enc = any(period_during_mp_days(x.get("period", {})) for x in enc_in(QUAL_ENC))
    ipp = 18 <= age <= 85 and htn and qual_enc
    # Denominator exclusions
    hospice = (any(any(anyin(x.get("type", [{}])[0] if x.get("type") else {}, INPATIENT) for _ in [0]) and
                   codes(x.get("hospitalization", {}).get("dischargeDisposition")) & HOSPICE_DISPO and during_day(ts(x.get("period", {}).get("end")))
                   for x in finished if any(anyin(t, INPATIENT) for t in x.get("type", [])))
               or any(period_overlaps_mp_days(x.get("period", {})) for x in enc_in(HOSPICE_ENC))
               or any(anyin(o.get("code"), HOSPICE_MDS) and o.get("status") in {"final", "amended", "corrected"} and codes(o.get("valueCodeableConcept")) & {YES}
                      and during_day(ts(o.get("effectiveDateTime"))) for o in R["Observation"])
               or any(anyin(s.get("code"), HOSPICE_SR) and s.get("status") in {"active", "completed"} and s.get("intent") in {"order", "original-order", "reflex-order", "filler-order", "instance-order"}
                      and during_day(ts(s.get("authoredOn"))) for s in R["ServiceRequest"])
               or any(anyin(p.get("code"), HOSPICE_SR) and p.get("status") == "completed" and during_day(ts(p.get("performedDateTime") or p.get("performedPeriod", {}).get("start"))) for p in R["Procedure"])
               or any(anyin(c.get("code"), HOSPICE_DX) and overlaps(prevalence(c), MP_START, MP_END) for c in conds))
    preg_renal = any(anyin(c.get("code"), PREG_RENAL) and overlaps(prevalence(c), MP_START, MP_END) for c in conds)
    esrd_proc = any(anyin(p.get("code"), ESRD_PROC) and p.get("status") == "completed" for p in R["Procedure"])
    esrd_enc = any(ts(x.get("period", {}).get("start")) is not None and ts(x["period"]["start"]) <= MP_END for x in enc_in(ESRD_ENC))
    def obs_ok(o): return o.get("status") in {"final", "amended", "corrected"}
    frailty = (any(anyin(d.get("code"), FRAILTY_DEV) and d.get("status") in {"active", "completed"} and during_day(ts(d.get("authoredOn"))) for d in R["DeviceRequest"])
               or any(anyin(o.get("code"), EQUIP_USED) and obs_ok(o) and codes(o.get("valueCodeableConcept")) & FRAILTY_DEV and during_day(ts(o.get("effectiveDateTime"))) for o in R["Observation"])
               or any(anyin(c.get("code"), FRAILTY_DX) and overlaps(prevalence(c), MP_START, MP_END) for c in conds)
               or any(period_overlaps_mp_days(x.get("period", {})) for x in enc_in(FRAILTY_ENC))
               or any(anyin(o.get("code"), FRAILTY_SYM) and o.get("status") in {"preliminary", "final", "amended", "corrected"} and during_day(ts(o.get("effectiveDateTime"))) for o in R["Observation"]))
    adv_ill = any(anyin(c.get("code"), ADV_ILL) and prevalence(c) is not None and YEAR_BEFORE.date() <= prevalence(c)[0].date() <= D1 for c in conds)
    def med_period(m):
        dr = m.get("dispenseRequest", {}).get("validityPeriod", {}); s = ts(dr.get("start")) or ts(m.get("authoredOn")); e = ts(dr.get("end"))
        return (s, e or s) if s else None
    dementia = any(anyin(m.get("medicationCodeableConcept"), DEMENTIA_MED) and m.get("status") == "active" and m.get("intent") in {"order", "original-order", "reflex-order", "filler-order", "instance-order"}
                   and med_period(m) is not None and med_period(m)[0].date() <= D1 and med_period(m)[1].date() >= YEAR_BEFORE.date() for m in R["MedicationRequest"])
    frail_rule = (66 <= age <= 80 and frailty and (adv_ill or dementia)) or (age >= 81 and frailty)
    housing = sorted([o for o in R["Observation"] if anyin(o.get("code"), HOUSING) and obs_ok(o) and ts(o.get("effectiveDateTime")) and ts(o["effectiveDateTime"]).date() <= D1], key=lambda o: ts(o["effectiveDateTime"]))
    nursing = age >= 66 and bool(housing) and bool(codes(housing[-1].get("valueCodeableConcept")) & {NURSING_HOME})
    palliative = (any(anyin(o.get("code"), PALL_ASSESS) and obs_ok(o) and during_day(ts(o.get("effectiveDateTime"))) for o in R["Observation"])
                  or any(anyin(c.get("code"), PALL_DX) and overlaps(prevalence(c), MP_START, MP_END) for c in conds)
                  or any(period_overlaps_mp_days(x.get("period", {})) for x in enc_in(PALL_ENC))
                  or any(anyin(p.get("code"), PALL_PROC) and p.get("status") == "completed" and during_day(ts(p.get("performedDateTime") or p.get("performedPeriod", {}).get("start"))) for p in R["Procedure"]))
    denex = ipp and (hospice or preg_renal or esrd_proc or esrd_enc or frail_rule or nursing or palliative)
    # Numerator: qualifying BP readings
    bp = [o for o in R["Observation"] if "http://hl7.org/fhir/us/core/StructureDefinition/us-core-blood-pressure" in profiles(o) and obs_ok(o) and during_day(ts(o.get("effectiveDateTime")))]
    disq = [x for x in finished if any(anyin(t, INPATIENT | ED) for t in x.get("type", []))]
    def qualifying(o):
        t = ts(o["effectiveDateTime"]); d = t.date()
        no_disq = not any(ts(x.get("period", {}).get("start")) and ts(x.get("period", {}).get("end")) and ts(x["period"]["start"]).date() <= d <= ts(x["period"]["end"]).date() for x in disq)
        enc = enc_by_id.get((o.get("encounter") or {}).get("reference", "").split("/")[-1]); own_ok = enc is not None and enc.get("class", {}).get("code") not in ACUTE_CLASS
        return no_disq or own_ok
    q = [o for o in bp if qualifying(o)]
    num = False
    if ipp and not denex and q:
        last_day = max(ts(o["effectiveDateTime"]).date() for o in q)
        day_obs = [o for o in q if ts(o["effectiveDateTime"]).date() == last_day]
        def comp(o, code):
            for c in o.get("component", []):
                if (c.get("code", {}).get("coding") or [{}])[0].get("code") == code and "valueQuantity" in c: return c["valueQuantity"].get("value")
        sys_v = [comp(o, "8480-6") for o in day_obs if comp(o, "8480-6") is not None]; dia_v = [comp(o, "8462-4") for o in day_obs if comp(o, "8462-4") is not None]
        num = bool(sys_v) and bool(dia_v) and min(sys_v) < 140 and min(dia_v) < 90
    rows.append((pat["id"], int(ipp), int(ipp), int(denex), int(num)))
    totals["ipp"] += ipp; totals["denex"] += denex; totals["num"] += num
with open(out_csv, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["patient", "initial-population", "denominator", "denominator-exclusion", "numerator"]); w.writerows(rows)
print(f"patients {len(rows)}; IPP {totals['ipp']} DEN {totals['ipp']} DENEX {totals['denex']} NUM {totals['num']} (engine: 2513 / 2513 / 245 / 1470)")
