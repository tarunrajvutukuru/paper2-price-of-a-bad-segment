# Requirements-coverage matrix (gate 4; version 2026-12-13, drafted after the join proofs, the cm2 round trip and the CMS122 structural finding)

Earlier partial version (2026-12-08) kept at evidence/coverage_matrix_partial_2026-12-08.md. Rows are every retrieve in the measures' CQL
(grep over pkgs/cms165/cql and pkgs/cms122/cql, shared libraries included). Columns: the FHIR resource and profile the CQL reads; the v2 carrier;
what LinuxForHealth 1.0.19 (converter commit 4e104e5, bundled HAPI 2.3) does with it; how the clean arm delivers it; which population it feeds;
and the evidence. Every converter cell below is V (verified in this project: a full run, a probe set in tests/v2_probe_*, or the template source
read at the pinned commit, with the evidence file named). No cell is assumed; cells that still wait on a decision say so.

Two coverage counts per measure, both on data-element rows:
- v2-route coverage: the element reaches the engine through the message itself (generator emits it, converter produces a resource the measure
  reads, stage 4b/4c are R steps only).
- clean-arm coverage: the element reaches the engine in the clean arm by the v2 route OR by the declared stage 4d side channel (option D,
  2026-12-08; join rule proven 2026-12-12). Gate 1 (2026-12-10) and run jr1 (2026-12-12) prove clean-arm coverage is complete for CMS165:
  22,481/22,481 identical to the direct run.
Trigger 3 (protocol section 6, under-50% rule) is evaluated on v2-route coverage, because that is the route defects act on.

## CMS165FHIR v1.0.000, Controlling High Blood Pressure (all evidence files under evidence/)

| # | CQL retrieve (value set) | FHIR resource / profile | v2 carrier | converter 1.0.19 (verified) | clean arm delivers by | feeds | evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Patient age, sex (IPP) | Patient | PID-7, PID-8 | V: birthDate, gender | v2 | IPP | field check 500,961/0 (field_check); join proof 2 (DOB blank -> IPP 0) |
| 2 | Essential Hypertension (problem) | Condition, problems-health-concerns | PRB in PPR^PC1 (PRB-3, -13, -14, -16, -9) | V: category problem-list-item, clinicalStatus from PRB-14, onset/abatement at source precision | v2 | IPP | gate1_pass_2026-12-10; onset_precision_2026-12-08 |
| 3 | Essential Hypertension (encounter dx) | Condition, encounter-diagnosis | DG1 (DG1-3, -5) | V: category encounter-diagnosis, NO clinicalStatus (Condition.yml reads PRB-14/PRB-9 only); prevalenceInterval then never overlaps | v2 (carried; measure-invisible on this route) | IPP (redundant with row 2 for CMS165) | condition_status_check_2026-12-13 (v1 IPP 0); converter Condition.yml |
| 4 | Office Visit; Annual Wellness; Preventive Initial and Established; Home Healthcare; Telephone; Virtual; ED E and M; Encounter Inpatient | Encounter (type, status, period) | PV1-4 (type), PV1-2 (class), PV1-19 (visit), PV1-44/45; MSH-9.3 structure name | V: type code kept, code SYSTEM DROPPED (stage 4b rule 2 restores it from PV1-4.3, receiver policy); status finished; period | v2 + rule 2 | IPP (qualifying encounters); DENEX branches | arm A 2513 IPP; arm B 0 IPP (100% structural loss); structure_fix_rerun_2026-12-08 |
| 5 | Frailty Encounter; Palliative Care Encounter; Hospice Encounter; ESRD Monthly Outpatient Services | Encounter (type) | PV1-4 | V (same as row 4) | v2 + rule 2 | DENEX | gate 1 (hospice admission spanning the year boundary; overlap rule) |
| 6 | Blood pressure panel (systolic, diastolic) | Observation, US Core BP profile | OBR 85354-9 + OBX x2 (ORU^R01), OBX-3/5/6/14; no SPM | V: two Observations, no category (converter writes category only with SPM-4); stage 4b rule 1 builds the panel with hasMember from the message's panel code (R, invertible) | v2 + rule 1 | NUM | 25,905 panels, 0 unpaired, inverse 22,481/22,481; converter Observation.yml |
| 7 | Dialysis Services; Kidney Transplant; Hospice Care Ambulatory; Palliative Care Intervention | Procedure (status completed required) | PR1 in ADT (PR1-3, -5) | V: Procedure with identifier, subject and status "unknown" ONLY; no code, no date (Procedure.yml); IG delegates status to the implementer | stage 4d side channel | DENEX | converter_probes_session7 (P-rows); esrd_exclusion_path_2026-12-08; join proofs |
| 8 | ESRD; CKD Stage 5; Kidney Transplant Recipient; Pregnancy; Advanced Illness; Frailty Diagnosis; Hospice Diagnosis; Palliative Care Diagnosis (both Condition profiles) | Condition x2 profiles | PRB and DG1 | V (rows 2 and 3) | v2 (problem route) | DENEX | gate 1: no condition-based exclusion differs |
| 9 | Dementia Medications | MedicationRequest | RXE in RDE^O11 (RXE-2 with code system v3-rxNorm) | V: MedicationRequest; RxNorm URL only for the name v3-rxNorm, "RXNORM" becomes urn:id | stage 4d side channel | DENEX (frailty branch) | converter_probes_session7 (code-system rows); where_it_dies (6 of 123) |
| 10 | Hospice Care Ambulatory (order) | ServiceRequest | OBR in ORU^R01 or ORC/OBR in ORM^O01 | V: every ORU emits a ServiceRequest per OBR, status unknown | stage 4d side channel | DENEX | converter_probes_session7 |
| 11 | Frailty Device | DeviceRequest | no carrier in the converter: no DeviceRequest template exists (OMG unsupported; OBX CWE "equipment used" becomes an Observation) | V: none produced | stage 4d side channel | DENEX (frailty) | converter_probes_session7 (7b/7c) |
| 12 | Frailty Symptom; Medical equipment used; Housing status; Hospice care MDS; FACIT-Pal | Observation (simple; screening-assessment) | OBX (ORU^R01) CWE/NM | V: OBX CWE -> Observation with coded value; OBX TX -> none; no category without SPM | stage 4d side channel (direct-reference codes 45755-6, 98181-1, 71802-3, 71007-9 and the Frailty Symptom set) | DENEX | converter_probes_session7; side_channel.py |
| 13 | SDE Race, Ethnicity | Patient extensions (US Core race, ethnicity) | PID-10, PID-22 | V: PID-10 -> local extension (not US Core race); PID-22 dropped | v2 (SDE values not in US Core shape; no rate effect) | SDE only | converter_probes_session7; where_it_dies (SDE 123 of 123) |
| 14 | SDE Sex | Patient.gender | PID-8 | V | v2 | SDE | field check |
| 15 | SDE Payer | Coverage | IN1 (requires the correct MSH-9.3 structure name) | V: Coverage produced when the INSURANCE group parses | stage 4d side channel (Coverage copied) | SDE | converter_probes_session7 (IN1 rows); structure_fix_rerun |

Counts, CMS165: 15 rows. v2-route coverage: rows 1, 2, 3, 4, 5, 6, 8, 14 fully, 13 as values without US Core shape = 8 of 15 (53%), or 9 counting the
SDE row (60%). Clean-arm coverage: 15 of 15 (gate 1, jr1, cm2: identical to direct). Trigger 3: 53% v2-route coverage, above the 50% line; the seven
side-channel rows are exclusion and SDE elements, none on the IPP, encounter or numerator path, and are reported as such in Methods.

## CMS122FHIR v1.0.000, Diabetes: Glycemic Status Assessment Greater Than 9% (second measure, decided 2026-12-10; replaces CMS2, see end)

| # | CQL retrieve (value set) | FHIR resource / profile | v2 carrier | converter 1.0.19 (verified) | clean arm delivers by | feeds | evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Patient age 18 to 75 (IPP) | Patient | PID-7 | V | v2 | IPP | as CMS165 row 1 |
| 2 | Diabetes (774 codes incl. diabetic retinopathy) as ENCOUNTER DIAGNOSIS only | Condition, encounter-diagnosis, with prevalenceInterval overlapping the year (needs clinicalStatus or abatement) | PRB (problem route) or DG1 (visit route) | V: PRB -> problem-list-item with status (measure does not read it); DG1 -> encounter-diagnosis without status (never overlaps). BOTH ROUTES MEASURE-INVISIBLE: cm2 IPP 0 of 1433 | PENDING DECISION 2026-12-13: B = receiver rule 3 (problem-list Condition with delivered PRB-14 status also classed encounter-diagnosis; engine v3 = IPP 1) or C = CMS122 structural-only | IPP | cms122_v2_structural_loss_2026-12-13; condition_status_check_2026-12-13 |
| 3 | Office Visit; Annual Wellness; Preventive Initial and Established; Home Healthcare; Nutrition Services; Telephone; five MNT direct-reference codes; Encounter Inpatient (hospice/frailty branches) | Encounter (type) | PV1-4 | V (CMS165 row 4) | v2 + rule 2 | IPP (qualifying), DENEX | cm2: encounters identical to direct for the same patients (CMS165 identical) |
| 4 | HbA1c Laboratory Test (4548-4 and 4 other LOINC) | Observation, qicore-observation-lab, valueQuantity % | OBR/OBX NM in ORU^R01 + SPM (SPM-4 specimen type) | V: category laboratory ONLY with SPM-4 present (Observation.yml); with SPM: category laboratory, profile lab, unit %, status final, encounter linked, Specimen emitted | v2 (generator sends SPM-4 since 2026-12-12) | NUM (routes 1 and 2), DENOM-side "no assessment" route 3 | cm2 bundle inspection 2026-12-13; dry grid a1c (9 runs) |
| 5 | Glucose management indicator | Observation, lab | OBX | V (as row 4) | not present in Synthea (0 records) | NUM | second_measure_check_2026-12-10 |
| 6 | Hospice (encounter, ServiceRequest, Procedure, Observation MDS); Palliative Care (encounter, procedure, diagnosis, FACIT-Pal); Frailty (encounter, device, symptom, medication); Advanced Illness; Dementia Medications; Encounter Inpatient | as CMS165 rows 5, 7, 9 to 12 | as CMS165 | V (as CMS165) | v2 + rule 2 for encounters and diagnoses; stage 4d side channel for the rest | DENEX (34 of 1433 on direct) | gate 1 machinery; cm2 |
| 7 | SDE race, ethnicity, sex, payer | Patient, Coverage | PID-10/22/8, IN1 | V (CMS165 rows 13 to 15) | as CMS165 | SDE | as CMS165 |

Counts, CMS122: 7 rows. v2-route coverage today: rows 1, 3, 4, 5 (vacuous), parts of 6 and 7; row 2 (the IPP's diagnosis) is measure-invisible on
both v2 routes, so v2-route coverage of the IPP path is 0 and the measure scores IPP 0 through v2 (structural-loss row, 100% of the denominator,
same shape as CMS165 arm B). Under option B, rule 3 is a declared receiver policy (R step: representation only, status delivered by PRB-14, no fact
invented, deterministic, invertible, identical in every arm) and clean-arm coverage becomes 7 of 7, to be proven by a CMS122 gate 1 rerun
(expected 1433/1433/34/343, routes 0/2/341). Under option C, CMS122 stays as the structural row and the graded grid runs on CMS165 only.
Trigger 3 for CMS122 is evaluated after the decision.

## CMS2 (dropped 2026-12-10) and CMS138 (dropped 2026-12-10)
CMS2 has no truth column on this population (the coded screening interpretation is never recorded by Synthea; second_measure_check_2026-12-10).
CMS138 failed the pre-stated cessation threshold (Denominator 2 = 4 against 500; second_measure_direct_2026-12-10). Neither measure's rows are
carried further; the 2026-12-08 CMS2 rows remain in the archived partial version.

## Structural-loss rows carried into the registry (not severity-graded; prespecified)
1. CMS165, arm B: PV1-4 without a code system (converter drops it); 100% of the denominator (2026-12-08).
2. CMS165, rule-2-only arm (no side channel): exclusion-bearing resources never arrive; DENEX 124 instead of 245 (2026-12-10).
3. Both measures, SPM-absent arm: lab ORU without SPM-4, no laboratory category, HbA1c invisible to CMS122 (declared 2026-12-10; to run).
4. CMS122, native representation: chronic diagnosis as problem list or as status-less DG1, both measure-invisible; IPP 0 of 1433 (2026-12-12).

## What remains for gate 4 (after the B/C decision)
1. Author stamps in protocol/references/verified.md: HL7 V2-to-FHIR IG STU 1 (PR1 to Procedure map, DG1/PRB to Condition), QI-Core 6.0.0 IG
   (Condition profiles, prevalenceInterval in QICoreCommon), converter repository at commit 4e104e5 (Condition.yml, Observation.yml,
   Procedure.yml, DiagnosticReport.yml, ADT_A40.yml), eCQI CMS122v14 and CMS165v14 pages, MIPS benchmark file.
2. Literature pass with saved queries (leads listed in the tracker; none verified yet).
3. Recount after the decision; trigger 3 for CMS122; this file re-dated.
