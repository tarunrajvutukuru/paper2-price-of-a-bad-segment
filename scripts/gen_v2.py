#!/usr/bin/env python3
"""Stage 2, minimal generator: Synthea FHIR bundle -> HL7 v2 messages, per protocol/PROTOCOL.md generator conventions (2026-12-07).

Scope of the de-risking generator (declared): encounters whose period OVERLAPS the measurement year (start on or before its end
  and end, or start when no end, on or after its start; rule set 2026-12-10 after gate 1 named one hospice admission that started in the
  prior December and ended inside the year) and blood-pressure panels dated inside the measurement year;
all conditions regardless of date (chronic problems need their onset). Other observations, procedures, medications are not
emitted (coverage matrix records them as uncovered until the full generator).

Messages per patient:
  ADT^A04 per ambulatory/emergency encounter, ADT^A01 per inpatient encounter: PID, PV1 (class from Encounter.class;
      PV1-4 = Synthea Encounter.type code^display^SCT in arm A, empty in arm B; PV1-19 visit number = Encounter.id;
      PV1-44/45 from period), DG1 per Condition that references this encounter (SNOMED, DG1-5 onset as full DTM, DG1-6 F).
  PPR^PC1 per Condition: PID, PV1 of the encounter the Condition references in the source (PATIENT_VISIT group; added 2026-12-13 so the
      converter sets Condition.encounter from the message, the precondition of stage 4b rule 3), PRB with onset (PRB-16, full DTM to seconds), verification (PRB-13), status (PRB-14 active|resolved), PRB-9 abatement (full DTM).
  Onset/abatement carry the source precision (seconds); a date-only onset on a window boundary day is dropped by the
  engine (uncertain comparison), verified 2026-12-08 on patient 2a45d8a0 (results/raw/diag_2a45).
  ORU^R01 per BP panel 85354-9: PID, PV1 of the observation's encounter, OBR 85354-9, two OBX (8480-6, 8462-4), OBX-14 time.
  ORU^R01 per in-year HbA1c result 4548-4 (added 2026-12-12 for CMS122): PID, PV1, OBR 4548-4, one OBX NM (value, %), and an SPM
      segment (SPM-4 = 119297000^Blood specimen^SCT): the converter writes Observation.category "laboratory" only when SPM-4 is
      present (Observation.yml at the pinned commit), and the QI-Core lab profile is what the measure's retrieve reads. A lab
      result message without a specimen segment is a structural arm (decisions-log 2026-12-10), not a class.
All timestamps are local wall-clock with NO UTC offset (clean-arm convention); the receiver zone is pinned in the converter.
Deterministic: message control ids derive from resource ids. Output: OUT/<arm>/<patientId>/NNN_<kind>.hl7 and a manifest CSV.
Usage: python3 scripts/gen_v2.py --src DIR --out DIR --arm A|B [--year 2026] [--limit N]
"""
import argparse, csv, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2seg import seg, msh, pid, pv1, dg1, obr, obx, prb

def local_ts(iso, date_only=False):
    """'2026-10-08T10:26:18-04:00' -> '20261008102618' (offset dropped); date-only -> 'YYYYMMDD'."""
    if not iso: return ""
    d = iso[:10].replace("-", "")
    if date_only or "T" not in iso: return d
    t = iso[11:19].replace(":", "")
    return d + t

def ref_id(ref):
    if not ref: return None
    r = ref.get("reference", "") if isinstance(ref, dict) else ref
    return r.split(":")[-1].split("/")[-1]

NO_SPM = False
def gen_patient(bundle, arm, year):
    res = {e["resource"]["id"]: e["resource"] for e in bundle.get("entry", []) if "resource" in e}
    pat = next(r for r in res.values() if r["resourceType"] == "Patient")
    mrn = pat["id"]
    name = (pat.get("name") or [{}])[0]
    family = (name.get("family") or "Unknown"); given = " ".join(name.get("given") or ["Unknown"])
    sex = {"male": "M", "female": "F"}.get(pat.get("gender"), "O")
    dob = local_ts(pat.get("birthDate"), True)
    P = dict(mrn=mrn, family=family, given=given, dob=dob, sex=sex)
    encs = {r["id"]: r for r in res.values() if r["resourceType"] == "Encounter"}
    conds = [r for r in res.values() if r["resourceType"] == "Condition"]
    bps = [r for r in res.values() if r["resourceType"] == "Observation" and (r.get("code", {}).get("coding") or [{}])[0].get("code") == "85354-9"]
    a1cs = [r for r in res.values() if r["resourceType"] == "Observation" and (r.get("code", {}).get("coding") or [{}])[0].get("code") == "4548-4"]
    msgs = []
    def pv1_for(enc):
        cls = (enc.get("class") or {}).get("code", "AMB"); pclass = {"AMB": "O", "EMER": "E", "IMP": "I", "ACUTE": "I", "NONAC": "I"}.get(cls, "O")
        typ = (enc.get("type") or [{}])[0].get("coding", [{}])[0]
        enc_type = f"{typ.get('code')}^{typ.get('display','')}^SCT" if (arm == "A" and typ.get("code")) else None
        per = enc.get("period", {})
        return pv1(enc["id"], local_ts(per.get("start")), local_ts(per.get("end")), pclass, enc_type), pclass
    # ADT per in-year encounter
    for eid, enc in sorted(encs.items(), key=lambda kv: kv[1].get("period", {}).get("start", "")):
        start = enc.get("period", {}).get("start", "")
        end = enc.get("period", {}).get("end") or start
        if not (start[:4] <= str(year) and end[:4] >= str(year)): continue  # period overlaps the measurement year
        pv, pclass = pv1_for(enc)
        trig = "A01" if pclass == "I" else "A04"
        lines = [msh("ADT", trig, f"ADT-{eid[:8]}", local_ts(start)), seg("EVN", {1: trig, 2: local_ts(start)}), pid(**P), pv]
        n = 0
        for c in conds:
            if ref_id(c.get("encounter")) == eid:
                code = (c.get("code", {}).get("coding") or [{}])[0]
                n += 1; lines.append(dg1(n, code.get("code"), code.get("display", ""), "SCT", local_ts(c.get("onsetDateTime"))))
        msgs.append((f"adt_{trig}", lines))
    # PPR per condition (all dates)
    for c in sorted(conds, key=lambda r: r.get("onsetDateTime", "")):
        code = (c.get("code", {}).get("coding") or [{}])[0]
        clin = (c.get("clinicalStatus", {}).get("coding") or [{}])[0].get("code", "active")
        ver = (c.get("verificationStatus", {}).get("coding") or [{}])[0].get("code", "confirmed")
        onset = local_ts(c.get("onsetDateTime"))
        status = "active" if clin in ("active", "recurrence", "relapse") else "resolved"
        abate = local_ts(c.get("abatementDateTime")) if status == "resolved" else None
        p = prb(1, code.get("code"), code.get("display", ""), "SCT", onset, c["id"], status=status, verification=ver, date=onset or "19000101", abatement=abate)
        lines = [msh("PPR", "PC1", f"PPR-{c['id'][:8]}", onset if onset else "19000101000000"), pid(**P)]
        enc = encs.get(ref_id(c.get("encounter")))
        if enc: lines.append(pv1_for(enc)[0])  # PATIENT_VISIT group: the encounter the source records for this problem (added 2026-12-13)
        lines.append(p)
        msgs.append(("ppr_PC1", lines))
    # ORU per in-year BP panel
    for o in sorted(bps, key=lambda r: r.get("effectiveDateTime", "")):
        eff = o.get("effectiveDateTime", "")
        if not eff.startswith(str(year)): continue
        enc = encs.get(ref_id(o.get("encounter")))
        comps = {(c.get("code", {}).get("coding") or [{}])[0].get("code"): c.get("valueQuantity", {}).get("value") for c in o.get("component", [])}
        if comps.get("8480-6") is None or comps.get("8462-4") is None: continue
        lines = [msh("ORU", "R01", f"ORU-{o['id'][:8]}", local_ts(eff)), pid(**P)]
        if enc: lines.append(pv1_for(enc)[0])
        lines += [obr(1, "85354-9", "Blood pressure panel", "LN", local_ts(eff)),
                  obx(1, "8480-6", "Systolic blood pressure", "LN", comps["8480-6"], "mm[Hg]", local_ts(eff)),
                  obx(2, "8462-4", "Diastolic blood pressure", "LN", comps["8462-4"], "mm[Hg]", local_ts(eff))]
        msgs.append(("oru_R01", lines))
    # ORU per in-year HbA1c result, with a specimen segment
    for o in sorted(a1cs, key=lambda r: r.get("effectiveDateTime", "")):
        eff = o.get("effectiveDateTime", "")
        if not eff.startswith(str(year)): continue
        vq = o.get("valueQuantity") or {}
        if vq.get("value") is None: continue
        enc = encs.get(ref_id(o.get("encounter")))
        lines = [msh("ORU", "R01", f"ORU-{o['id'][:8]}", local_ts(eff)), pid(**P)]
        if enc: lines.append(pv1_for(enc)[0])
        lines += [obr(1, "4548-4", "Hemoglobin A1c/Hemoglobin.total in Blood", "LN", local_ts(eff)),
                  obx(1, "4548-4", "Hemoglobin A1c/Hemoglobin.total in Blood", "LN", vq["value"], "%", local_ts(eff))]
        if not NO_SPM: lines.append(seg("SPM", {1: "1", 2: o["id"][:20], 4: "119297000^Blood specimen^SCT", 17: local_ts(eff)}))
        msgs.append(("oru_R01", lines))
    return mrn, msgs

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--src", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--arm", choices=["A", "B"], required=True); ap.add_argument("--year", type=int, default=2026); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--no-spm", action="store_true", help="structural arm (2026-12-10): lab ORU without the SPM segment")
    a = ap.parse_args()
    global NO_SPM; NO_SPM = a.no_spm
    files = sorted(f for f in glob.glob(os.path.join(a.src, "*.json")) if not os.path.basename(f).startswith(("hospital", "practitioner")))
    if a.limit: files = files[:a.limit]
    outroot = os.path.join(a.out, a.arm); os.makedirs(outroot, exist_ok=True)
    rows = []; tot = {"adt": 0, "ppr": 0, "oru": 0}
    for f in files:
        mrn, msgs = gen_patient(json.load(open(f)), a.arm, a.year)
        d = os.path.join(outroot, mrn); os.makedirs(d, exist_ok=True)
        counts = {"adt": 0, "ppr": 0, "oru": 0}
        for i, (kind, lines) in enumerate(msgs):
            open(os.path.join(d, f"{i:04d}_{kind}.hl7"), "w").write("\r".join(lines) + "\r")
            counts[kind.split("_")[0]] += 1
        for k in tot: tot[k] += counts[k]
        rows.append([mrn, os.path.basename(f), counts["adt"], counts["ppr"], counts["oru"]])
    with open(os.path.join(a.out, f"manifest_{a.arm}.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["mrn", "source_file", "adt", "ppr", "oru"]); w.writerows(rows)
    print(f"arm {a.arm}: {len(files)} patients -> {tot['adt']} ADT, {tot['ppr']} PPR, {tot['oru']} ORU messages in {outroot}")
if __name__ == "__main__": main()
