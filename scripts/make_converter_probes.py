#!/usr/bin/env python3
"""Session 7 converter probes (leads P1 to P9 in evidence/practice_leads_2026-12-08.md). One message per lead, synthetic patient P0007.
Expectation written per probe (LEAD = what the template reading predicts; the converter's output decides). Output: tests/v2_probe_session7/.
Run: java -jar tools/v2fhir/target/v2fhir.jar tests/v2_probe_session7 pkgs/probe_out/session7 America/New_York ; python3 scripts/inspect_probe_out.py pkgs/probe_out/session7"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from v2seg import *
OUT = "tests/v2_probe_session7"; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
P = dict(mrn="P0007", family="Probe", given="Seven", dob="19580415", sex="M")
T = "20261014093000"
def write(name, lines): open(os.path.join(OUT, name), "w", newline="").write("\r".join(lines) + "\r")
def pr1(set_id, code, text, system, ts, ftype="P"): return seg("PR1", {1: str(set_id), 3: f"{code}^{text}^{system}", 5: ts, 6: ftype})
def orc(control, placer, status="", ts=T): return seg("ORC", {1: control, 2: placer, 5: status, 9: ts, 15: ts})
def rxe(code, text, system, ts=T): return seg("RXE", {1: f"^^^{ts}", 2: f"{code}^{text}^{system}", 3: "10", 5: "mg", 32: ts})
def in1(): return seg("IN1", {1: "1", 2: "MCRB^Medicare Part B", 3: "MCR", 4: "Medicare", 15: "MB", 17: "SEL"})
adt = lambda extra, trig="A04": [msh("ADT", trig, "PRB" + trig, T), seg("EVN", {1: trig, 2: T}), pid(**P),
                                   pv1("V7001", T, "20261014100000", "O", "185349003^Encounter for check up^SCT")] + extra
# P1: PR1 code and date. LEAD: Procedure has no code and no performed date.
write("p1a_pr1_cpt_cptm.hl7", adt([pr1(1, "90937", "Hemodialysis repeated evaluation", "CPTM", T)]))
write("p1b_pr1_cpt_c4.hl7",   adt([pr1(1, "90937", "Hemodialysis repeated evaluation", "C4", T)]))
write("p1c_pr1_sct.hl7",      adt([pr1(1, "302497006", "Hemodialysis", "SCT", T)]))
# P2: code-system names. LEAD: C4 -> urn:id:C4; RXNORM -> urn:id; I10 always ICD-10-CM; SCT/LN/I10/NDC correct.
write("p2a_dg1_i10.hl7",      adt([dg1(1, "N18.6", "End stage renal disease", "I10", T)]))
write("p2b_dg1_pcs_as_i10.hl7", adt([dg1(1, "5A1D70Z", "Performance of urinary filtration", "I10", T)]))
# P3: ServiceRequest from ORC/OBR in ORM^O01. LEAD: created with code from OBR-4, status from ORC-5 (empty -> unknown), intent order.
orm = lambda control, status, obr4: [msh("ORM", "O01", "PRBORM" + status, T), pid(**P), pv1("V7001", T, "20261014100000", "O"),
                                     orc(control, "PL7001", status), obr(1, *obr4, T)]
write("p3a_orm_hospice_sct_sc.hl7", orm("NW", "SC", ("385763009", "Hospice care", "SCT")))
write("p3b_orm_hospice_sct_nostatus.hl7", orm("NW", "", ("385763009", "Hospice care", "SCT")))
write("p3c_oru_obr_no_servicerequest.hl7", [msh("ORU", "R01", "PRBORU3", T), pid(**P), pv1("V7001", T, "20261014100000", "O"),
      obr(1, "385763009", "Hospice care", "SCT", T), obx(1, "8480-6", "Systolic blood pressure", "LN", 130, "mm[Hg]", T)])
# P4: devices. LEAD: no DeviceRequest ever; OBX-18 only Device path. Probe an ORM with a HCPCS E-code and an OBX CWE "Medical equipment used".
write("p4a_orm_dme_hcpcs.hl7", orm("NW", "SC", ("E0130", "Walker rigid", "HCPCS")))
write("p4b_obx_equipment_used.hl7", [msh("ORU", "R01", "PRBORU4", T), pid(**P), pv1("V7001", T, "20261014100000", "O"),
      obr(1, "75297-0", "Medical equipment used", "LN", T),
      seg("OBX", {1: "1", 2: "CWE", 3: "75297-0^Medical equipment used^LN", 5: "705423001^Walker^SCT", 11: "F", 14: T})])
# P5: unsupported message types. LEAD: OMG^O19 fails to convert.
write("p5_omg_o19.hl7", [msh("OMG", "O19", "PRBOMG", T), pid(**P), pv1("V7001", T, "20261014100000", "O"), orc("NW", "PL7002", "SC"),
      obr(1, "385763009", "Hospice care", "SCT", T)])
# P6: medications. LEAD: RDE RXE-2 -> MedicationRequest; v3-rxNorm maps, RXNORM does not; status from ORC-5; no period end.
rde = lambda system, tag: [msh("RDE", "O11", "PRBRDE" + tag, T), pid(**P), pv1("V7001", T, "20261014100000", "O"), orc("NW", "PL7003", "SC"),
                           rxe("314076", "donepezil 10 MG oral tablet", system)]
write("p6a_rde_rxnorm_v3.hl7", rde("v3-rxNorm", "A"))
write("p6b_rde_rxnorm_name.hl7", rde("RXNORM", "B"))
# P7: PV1-2 other class, PV1-36 disposition. LEAD: class R keeps code without system; dischargeDisposition without system.
write("p7_pv1_class_r_disp50.hl7", [msh("ADT", "A03", "PRBA03", T), seg("EVN", {1: "A03", 2: T}), pid(**P),
      seg("PV1", {1: "1", 2: "R", 4: "185349003^Encounter for check up^SCT", 19: "V7002", 36: "50", 44: T, 45: "20261014100000"})])
# P8: race, ethnicity, coverage. LEAD: PID-10 -> converter-local extension; PID-22 unmapped; IN1 -> Coverage without type.
write("p8_pid10_pid22_in1.hl7", [msh("ADT", "A04", "PRBA04R", T), seg("EVN", {1: "A04", 2: T}),
      seg("PID", {1: "1", 3: "P0007^^^CLINIC^MR", 5: "Probe^Seven", 7: "19580415", 8: "M", 10: "2106-3^White^CDCREC", 22: "2186-5^Not Hispanic or Latino^CDCREC"}),
      pv1("V7001", T, "20261014100000", "O"), in1()])
# P9: CMS2 screening result. LEAD: CWE value with SCT -> Observation with valueCodeableConcept; NM score -> valueQuantity; TX -> no Observation.
write("p9_phq_cwe_nm_tx.hl7", [msh("ORU", "R01", "PRBORU9", T), pid(**P), pv1("V7001", T, "20261014100000", "O"),
      obr(1, "73832-8", "Adult depression screening assessment", "LN", T),
      seg("OBX", {1: "1", 2: "CWE", 3: "73832-8^Adult depression screening assessment^LN", 5: "428181000124104^Depression screening positive^SCT", 11: "F", 14: T}),
      seg("OBX", {1: "2", 2: "NM", 3: "44261-6^PHQ-9 total score^LN", 5: "14", 6: "{score}^score^UCUM", 11: "F", 14: T}),
      seg("OBX", {1: "3", 2: "TX", 3: "44261-6^PHQ-9 total score^LN", 5: "14 - moderate", 11: "F", 14: T})])
print("wrote", len(os.listdir(OUT)), "probes to", OUT)
