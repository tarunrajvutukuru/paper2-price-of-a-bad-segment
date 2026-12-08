# Requirements-coverage matrix (gate 4; partial version 2026-12-08, completed before gate 1)

Rows are every retrieve in the measures' CQL (grep of `[Type: "ValueSet"]` and profile retrieves over pkgs/cms165/cql and pkgs/cms2/cql,
2026-12-08). Columns: the FHIR resource/profile the CQL reads; the HL7 v2 segment that carries it under the HL7 V2-to-FHIR IG STU 1 (to be stamped
when cited; cells marked "IG: verify" have not yet been checked against the IG text); whether LinuxForHealth 1.0.19 produces that resource from
that segment (V = verified in this project's runs; ? = not yet tested); whether the minimal generator (de-risking, 2026-12-07) and the full
generator (item 4.3, planned) emit it; which population the element feeds; and what the de-risking run showed (evidence/ files).
Coverage is counted on data-element rows, per measure, as "full generator emits it AND converter produces it" over all rows. The under-50% rule
(protocol section 6) is evaluated on the completed matrix before gate 1, not on this partial version.

## CMS165FHIR v1.0.000, Controlling High Blood Pressure

| # | CQL retrieve (value set) | FHIR resource / profile | v2 carrier | converter 1.0.19 | minimal gen | full gen (planned) | feeds | de-risking evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Patient age, sex (IPP) | Patient | PID-7, PID-8 | V | yes | yes | IPP | field check 500,961/0 |
| 2 | Essential Hypertension (problem) | Condition, problems-health-concerns | PRB (PPR^PC1), PRB-13/14/16 | V | yes | yes | IPP | 2513/2513 IPP; onset precision fix |
| 3 | Essential Hypertension (encounter dx) | Condition, encounter-diagnosis | DG1-3/5 | V (no clinicalStatus by design) | yes | yes | IPP | documented converter effect |
| 4 | Office Visit; Annual Wellness Visit; Preventive Care Initial and Established; Home Healthcare; Telephone; Virtual; ED E and M; Encounter Inpatient | Encounter (type) | PV1-4 (type), PV1-2 (class), PV1-19/44/45 | V, but PV1-4 code system dropped (stage 4b rule 2 repair, receiver policy) | yes, SNOMED types from Synthea | yes | IPP (qualifying), frailty, hospice, ESRD branches | arm A 2513 IPP; arm B 0 IPP (100% structural loss) |
| 5 | Frailty Encounter; Palliative Care Encounter; Hospice Encounter; ESRD Monthly Outpatient Services | Encounter (type) | PV1-4 | V (same repair) | only if Synthea emits the type | yes, type passthrough | DENEX | hospice services died in 2 of 123 |
| 6 | Blood pressure panel (systolic, diastolic) | Observation, US Core BP profile | OBX x2 (ORU^R01), OBX-3/5/14 | V as two Observations; panel by stage 4b rule 1 (retains components, hasMember) | yes | yes | NUM | 25,905 panels, 0 unpaired; rule 1 invertible |
| 7 | Dialysis Services; Kidney Transplant; Hospice Care Ambulatory; Palliative Care Intervention | Procedure | PR1 (ADT) | ? | no | yes (PR1) | DENEX | ESRD procedures died in 121 of 123 |
| 8 | End Stage Renal Disease; CKD Stage 5; Kidney Transplant Recipient; Pregnancy; Advanced Illness; Frailty Diagnosis; Hospice Diagnosis; Palliative Care Diagnosis (both Condition profiles) | Condition x2 profiles | PRB and DG1 | V | yes (all Synthea conditions emitted) | yes | DENEX | no condition-based exclusion died |
| 9 | Dementia Medications | MedicationRequest | RXE/RXO (RDE^O11 or OMP^O09); IG: verify | ? | no | yes | DENEX (frailty branch) | died in 6 of 123 |
| 10 | Hospice Care Ambulatory (order) | ServiceRequest | ORC/OBR (ORM^O01 or in ORU); IG: verify | ? (ServiceRequest seen in ORU output) | no | yes | DENEX | not separable in the 123 |
| 11 | Frailty Device | DeviceRequest | no direct v2 carrier in STU 1 as far as known; IG: verify | ? | no | decide: carry via ORC/OBR supply order or declare uncovered | DENEX (frailty) | not evaluated |
| 12 | Frailty Symptom; Medical equipment used; Housing status; Hospice care MDS; FACIT-Pal | Observation (simple, screening-assessment) | OBX (ORU^R01) | V for OBX generally; profile tagging by content table | no | yes if Synthea emits them (check density) | DENEX | not evaluated |
| 13 | SDE Race, Ethnicity | Patient extensions (US Core) | PID-10, PID-22 | ? | no | yes | SDE only, no rate effect | died in 123 of 123 (SDE only) |
| 14 | SDE Sex | Patient.gender | PID-8 | V | yes | yes | SDE | ok |
| 15 | SDE Payer | Coverage | IN1 | ? | no | yes | SDE | not evaluated |

Preliminary count, CMS165: 15 element rows; minimal generator covers rows 1 to 6, 8, 14 = 8 of 15 (53%); full generator plan covers 14 or 15 of 15
pending row 11; converter production verified for 7 rows, unverified for 7 (rows 7, 9, 10, 11, 12 partly, 13, 15). The unverified converter cells are
tested one by one in item 4.3 before any coverage claim is made.

## CMS2FHIR v1.0.000, Preventive Care and Screening: Depression Screening and Follow-Up

| # | CQL retrieve (value set) | FHIR resource / profile | v2 carrier | converter 1.0.19 | minimal gen | full gen (planned) | feeds | evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Patient age (12+) | Patient | PID-7 | V | yes | yes | IPP | field check |
| 2 | Encounter to Screen for Depression; Physical Therapy Evaluation; Telephone Visits | Encounter (type) | PV1-4 | V (repair) | yes if Synthea type is in the set | yes | IPP | checklist item 10, session 7 |
| 3 | Adult and Adolescent depression screening assessment (PHQ etc.) with result | Observation, screening-assessment, with value | OBX (ORU^R01), OBX-3/5/14 | V | no (BP only) | yes; KT1: 2,309 PHQ-2 observations in 339 patients | NUM | not yet through the chain |
| 4 | Bipolar Disorder | Condition | PRB / DG1 | V | yes if present | yes | DENEX | |
| 5 | Follow Up for Adult/Adolescent Depression | Procedure | PR1 | ? | no | yes | NUM | |
| 6 | Referral for Adult/Adolescent Depression | ServiceRequest | ORC/OBR; IG: verify | ? | no | yes | NUM | |
| 7 | Adult/Adolescent Depression Medications | MedicationRequest | RXE/RXO; IG: verify | ? | no | yes | NUM | |
| 8 | SDE race, ethnicity, sex, payer | Patient, Coverage | PID-10/22/8, IN1 | partly ? | sex only | yes | SDE | |

Preliminary count, CMS2: 8 rows; minimal covers 1, 2, 4 (and sex) = 3 of 8 (38%); full generator plan 8 of 8 pending converter verification of rows 5 to 8.
CMS2's numerator depends on screening results and follow-up actions that the de-risking run never produced; checklist item 10 is the first pass.

## What completes this matrix before gate 1
1. Stamp the v2 carrier column against the HL7 V2-to-FHIR IG STU 1 text (every "IG: verify" cell).
2. Test every "?" converter cell with a probe message, as PV1-4 was tested (tests/v2_probe_*), and record the result in evidence/.
3. Check Synthea density for rows CMS165-12 and CMS2-3/5/6/7 on the pinned population (count of patients with at least one record).
4. Recount coverage on the completed cells; apply the under-50% rule per measure (protocol section 6).
