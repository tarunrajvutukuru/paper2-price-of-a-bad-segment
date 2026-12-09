# Session 7 converter probes (LinuxForHealth 1.0.19, commit 4e104e5631ca6a23bc22643f38101b8ef463c4f6), 2026-12-08

31 probe messages (tests/v2_probe_session7, _7b, _7c), converted by tools/v2fhir with zone America/New_York; raw inspector output in
evidence/converter_probes_session7*_2026-12-08.txt. Leads from evidence/practice_leads_2026-12-08.md.

| lead | probe result | status |
| --- | --- | --- |
| P1 PR1 -> Procedure without code or date | Procedure resource carries identifier, status "unknown", subject only, for CPTM, C4 and SCT alike, in A01, A03 and (with the correct structure name) A04, A08. Source read at the pinned commit: src/main/resources/hl7/resource/Procedure.yml maps id, identifier (PR1.19.1 or MSH.7), identifier (visit number), status constant "unknown", subject; no line for PR1-3 or PR1-5. | CONFIRMED, by design |
| P2 I10 always ICD-10-CM | DG1 N18.6^I10 and 5A1D70Z^I10 both -> http://hl7.org/fhir/sid/icd-10-cm | CONFIRMED |
| P3 ServiceRequest from ORM, status from ORC-5 | ORM^O01 ORC NW + OBR-4 385763009^SCT -> ServiceRequest code SNOMED, intent order, status active (ORC-5 SC) or unknown (ORC-5 empty), authoredOn | CONFIRMED |
| P3 "no ServiceRequest from ORU" | ORU^R01 produces a ServiceRequest (status unknown, code from OBR-4) and a DiagnosticReport in addition to the Observations. Every BP ORU of the full runs therefore produced a ServiceRequest coded 85354-9 (in no CMS165 ServiceRequest value set; harmless there; watch for CMS2) | LEAD WRONG; converter effect recorded |
| P4 no DeviceRequest | No DeviceRequest from ORM with HCPCS E0130 (ServiceRequest with system http://terminology.hl7.org/CodeSystem/HCPCS instead); OBX CWE 75297-0 "Medical equipment used" with SNOMED value -> Observation with valueCodeableConcept SNOMED (a usable frailty-device path if Synthea emits it) | CONFIRMED |
| P5 OMG^O19 unsupported | FAILED: Message type not yet supported OMG_O19 | CONFIRMED |
| P6 RxNorm naming; no period end | RXE-2 ^v3-rxNorm -> http://www.nlm.nih.gov/research/umls/rxnorm; ^RXNORM -> urn:id:RXNORM; dispenseRequest.validityPeriod start only; status active from ORC-5 SC | CONFIRMED |
| P7 PV1-2 R, PV1-36 50 | class None|R; dischargeDisposition None|50 | CONFIRMED |
| P8 race, ethnicity, coverage | PID-10 -> Patient extension local-race-cd; PID-22 absent; IN1 -> Coverage status active (with the correct structure name; absent otherwise) | CONFIRMED (Coverage present, type not inspected) |
| P9 OBX CWE / NM / TX | CWE 73832-8 with SCT value -> Observation valueCodeableConcept; NM 44261-6 -> valueQuantity 14 {score}; TX -> no Observation | CONFIRMED |

## Finding about our generator (session 7c)
With MSH-9.3 = ADT_A04 or ADT_A08 (trigger names used as structure names), A04/A08 messages produced no Procedure and no Coverage; with the
standard structure ADT_A01 they do. The parser falls back to a generic parse when the declared structure does not exist; top-level segments
(PID, PV1, DG1, OBX) still convert, grouped segments (PROCEDURE/PR1, INSURANCE/IN1) do not. The minimal generator sent no grouped segments,
so every earlier run is unaffected in content, but the messages were non-conformant and HAPI 2.3 default validation did not flag it
(boundary of "strict" extended: structure names are not validated). Fixed in scripts/v2seg.py (STRUCTURE map) 2026-12-08; expectation for the
confirmation rerun (full4): identical to full2r on every patient and every canonical bundle.

## Consequence
Through this converter version, no v2 message delivers a procedure code or date to FHIR: ADT PR1 is mapped without them; ORM/ORU yield
ServiceRequest and DiagnosticReport; DFT^P03 drops FT1; OMG unsupported. CMS165 procedure-based exclusions (121 of the 123 round-trip
differences) are unreachable without a receiver-side step. Decision deferred to the C probe (second converter's PR1 behaviour), per the
independent review of 2026-12-08: options A (stage 4b rule 3 building the Procedure from PR1 per the V2-to-FHIR IG, elements limited to what
the IG maps from fields present, fixed values only the IG's own) or D (exclusion-bearing resources delivered to every arm through a declared
clean side channel modelling the claims/CCD route, with H1's exclusion component then testable only through the identity classes). B (declare
and drop the exclusion component) rejected. Accepted from the review regardless of A/D: a third clean arm (rule 2 only, no rule 3); a prespecified
Tier-1 result row "structural losses of the v2 route through this converter at this version, before any injected defect", one table and one
paragraph, every loss attributed to the converter version and template; the C probe mandatory before freeze; invertibility of rule 3 checked
including references; the 121's matching codes and code systems in Synthea-direct confirmed before any rule is built.

## Confirmation rerun after the MSH-9.3 structure-name fix (full4, 2026-12-08 evening)
Minimal generator rerun on the whole population with the corrected structure names (scripts/v2seg.py STRUCTURE). Totals IPP 2513 DEN 2513
DENEX 122 NUM 1557 (results/score_rt_full4_A.md). Against full2r: per-patient membership identical 22,481/22,481
(results/compare_rt_full2r_A_vs_rt_full4_A.md); bundles identical in canonical form 22,481/22,481 (evidence/structure_fix_rerun_2026-12-08.txt).
Expectation met; the fix is content-neutral for the minimal generator and full4 is the reference assembly going forward.
