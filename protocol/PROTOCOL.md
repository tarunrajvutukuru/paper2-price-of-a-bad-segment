# Protocol - Paper 2: The Price of a Bad Segment
Status: NOT FROZEN. Authoritative working protocol = Proposal v1.5 (living doc).
This file becomes the frozen protocol text at the OSF freeze; until then it is a pointer.
Git conventions: one commit per step; no amend; no force-push; tags are never moved - a wrong tag gets a new name.

## Repository layout (from 2026-12-06)
- docs/        handoffs, handout, brief, dated proposal snapshots (the proposal document is the living copy)
- protocol/    PROTOCOL.md, decisions-log.md, numbers-registry.md, references/verified.md, condition-and-outcome registry (at freeze)
- scripts/     bundle builder, generator, injector, run scripts (nothing reported from an untagged script)
- evidence/    dated observations from run output; append-only
- results/     run outputs; raw files local only, summaries tracked
- pkgs/        measure packages, test cases, value-set bundles; gitignored (large, re-downloadable; versions recorded in evidence/)

## Pins (status as of 2026-12-06)
| Component | Pin | Status |
| --- | --- | --- |
| HL7 v2 to FHIR converter | LinuxForHealth hl7v2-fhir-converter 1.0.19 (bundles HAPI 2.3: hapi-base, hapi-structures-v26, read from the jar 2026-12-08; parses every message with the 2.6 canonical model); ZoneId set explicitly America/New_York | Pinned |
| FHIR version | 4.0.1 (declared by both dQM packages) | Pinned, evidence/profile_versions_2026-12-06.txt |
| QI-Core | 6.0.0 (declared by both dQM packages); QICoreCommon 4.0.000 | Pinned, same evidence |
| US Core | 6.1.0 (the version QI-Core 6.0.0 depends on; H4 middle level) | stamped 2026-12-13 (QI-Core 6.0.0 IG dependency list) |
| Measure packages | CMS122FHIR-v1.0.000 and CMS165FHIR-v1.0.000 (ONC CQM-8399 draft); CMS2FHIR-v1.0.000, pinned 2026-12-06, was replaced by CMS122 on 2026-12-10 (v1.9 row 1) | Pinned |
| VSAC value-set release | manifest ecqm-fhir-update-2025 (canonical http://cts.nlm.nih.gov/fhir/Library/ecqm-fhir-update-2025), applied to every $expand for both measures by scripts/build_bundle.py | Pinned 2026-12-07: CMS2 36/36 under it; ecqm-update-2025-05-08 and ecqm-update-2026-05-14 also 36/36 (evidence/testcases_cms2_*_2026-12-07.txt) |
| fqm-execution | 1.8.6 (Homebrew, /opt/homebrew/bin) on Node v26.13.1, default profile trust ON; input bundles carry meta.profile set by stage 4c (scripts/tag_profiles.py, fixed content table). Measurement period evaluated by the engine in UTC (verified 2026-12-08: first half ends 2026-07-01T00:00:00+00:00) | Pinned 2026-12-07; CMS2 36/36 and CMS165 deck 16/16 with profile trust on. --trust-meta-profile false WITHDRAWN 2026-12-07: on realistic records it counts every Observation as a BP reading (evidence/synthea_pin_2026-12-07.txt) |
| Synthea | synthetichealth/synthea commit d9d07a6eef91ee5144293b42ab64224d84d124f8 (Paper 1 build), jar sha256 in evidence/synthea_pin_2026-12-07.txt; population seed 20261207, clinician seed 20261207, reference date 2026-12-31, Virginia, FHIR only, 3-year history, scripts/gen_population.sh | Pinned 2026-12-07 |
| HL7 FHIR validator | validator_cli 7.0.10 (built 2026-12-09, sha256 ffbde7e60e6a949a...), R4 4.0.1, hl7.fhir.us.core#6.1.0, hl7.fhir.us.qicore#6.0.0, terminology server off | pinned 2026-12-14 (evidence/validator_integration_2026-12-14.md) |

## Stage 4b: profile normalization (decided 2026-12-07, pre-freeze; evidence/converter_structure_2026-12-07.txt)
Rule: repair representation of a fact the message carried; never infer a fact the message did not carry. Applied identically to every arm; each rule reports counts per condition as a diagnostic.
1. BP panel assembly (scripts/normalize_bp.py): a systolic (8480-6) and diastolic (8462-4) Observation sharing subject, effectiveDateTime and encounter become one US Core blood-pressure panel (85354-9 with components). Unpaired readings are left and counted.
2. Encounter-type code-system repair: an Encounter.type coding with a code and no system, where the source PV1-4 carried an SCT or CPT identifier that the converter's fixed v2.6 parse discarded, gets that system re-attached. Counted.
Not permitted: deriving encounter type from patient class, service or location.
Round trip reported in two arms: A (repair applied; the instrument for experiments) and B (realistic table-0007 PV1-4 values; structural baseline, denominator expected 0).
Generator conventions (revised 2026-12-07, late):
- Message set models hospital-outpatient / HIE-style ADT plus results, not a practice EHR's native feed (practice EHRs mostly emit scheduling and billing messages); declared in Methods.
- Office visit = ADT^A04 (register outpatient); updates = ADT^A08; never A01 (inpatient admit). Converter templates exist for A04, A08, A34, A40, PPR_PC1 (verified in the 1.0.19 jar).
- Diagnoses, two routes, both run: realistic route = ICD-10-CM in DG1 on A04/A08 (I10 is in the pinned Essential Hypertension expansion; 16 SNOMED + 1 ICD-10-CM code); instrument route = PPR^PC1 with PRB carrying status, verification and onset (best case, declared). The realistic route loses the diagnosis gate because DG1 yields no clinicalStatus in this converter (evidence/converter_structure_2026-12-07.txt); reported as a structural finding, not repaired (status is a fact the message did not carry: inference, not permitted).
- Blood pressure = two OBX (8480-6, 8462-4) in ORU^R01 sharing OBR; panel assembly is stage 4b rule 1.
- The clean arm transports every encounter whose period overlaps the measurement year, not only those starting inside it (rule set 2026-12-10 after gate 1 named one hospice admission spanning the year boundary), and every blood-pressure panel dated inside it.
- Timestamps in the clean arm carry NO UTC offset (the normal state of real feeds) and carry the full precision the source has (DG1-5, PRB-16, PRB-9 as DTM to seconds; decided 2026-12-08 after a date-only onset on a window boundary day was dropped by the engine, evidence/onset_precision_2026-12-08.txt), with the receiver zone pinned to America/New_York in the converter. Timezone defect class: primary sub-condition (b) = correct message, wrong receiver-zone assumption; sub-condition (a) wrong explicit offset is rare and secondary. Injection points: OBX-14 (Observation.effectiveDateTime <- OBX.14 | OBX.19), PV1-44 and EVN-2 (Encounter.period); never MSH-7 (not used for clinical dates; verified in templates).
- Stage 0, identity resolution: messages are attributed to a patient by PID-3 MRN before conversion (today's per-patient merge made explicit). A message whose MRN does not resolve is dropped and counted under the outcome "dropped before conversion". Pipeline outcomes per defect are reported as where the loss occurs: identity, converter, IPP, denominator, exclusion, numerator.
- Defect class 5 redefined: primary form = silent PID-3 change on later messages (common), outcome expected at identity resolution; secondary form = ADT^A40 merge (converter-level). A34 is not generated (rare in ambulatory traffic). H1's bias-up candidates are therefore missing/wrong DOB and any duplicate that survives matching; stated in the protocol.
- Code-system swap class, three sub-forms: (a) local code in OBX-3.1 with L or a site name in OBX-3.3; (b) OBX-3.3 empty; (c) LOINC code with a wrong system string. Converter behaviour on each is tested when the injector is built.
- Arm B (realistic PV1-4): empty as primary, R as sub-variant; PV1-10 empty; never E for an office visit.
- Every generated message is parsed strictly with HAPI against v2.5.1 (or the declared version) and the pass rate reported; the derivation step, not the converters, is where an interface engineer will doubt the work.
- Converter-introduced effects are reported as their own row: fixed v2.6 parse, zone default when unpinned, PV1-4 system loss (three verified instances).
Normalization rule, tightened: a stage 4b step is permitted only if it is deterministic from message content plus the two standards, invertible to the original v2, and applied identically to clean and defective arms, never conditioned on the defect. Each step is labeled R (repair) or I (inference); only R steps run; denominators are reported with and without each R step. Stage 4c profile tagging (meta.profile from a fixed content table, scripts/tag_profiles.py) is an R step applied identically to every arm, controlled by both decks giving identical results; it is reported as a pin, not counted per condition. Engine content-based classification (--trust-meta-profile false) was withdrawn 2026-12-07.

## Pre-freeze apparatus acceptance checklist (added 2026-12-07; each item needs its output in evidence/ before the freeze tag)
Expectation is written before each test runs. Nothing is inferred from a sample where the full population can be tested.
1. Identical-path control: arm A run twice on the same input; assembled bundles and all population counts byte-identical.
2. No-change injection control: injector invoked with no change; result equals the clean arm exactly.
3. Full-population comparison: direct vs arm A on all patients, patient by patient; every difference classified as coverage gap, converter effect, or unexplained (unexplained = failure).
4. Invertibility of normalization: drop tags, split assembled panels, remove repaired systems; result equals raw converter output.
5. Generated v2 fidelity: strict HAPI parse pass rate for every message; field-by-field check of a sample against the Synthea source.
6. Zone handling: no-offset messages with pinned receiver zone reproduce Synthea local wall-clock times for all encounters and observations in the sample, including dates near DST changes. Also: the engine evaluates the measurement period in UTC (verified 2026-12-08); record whether fqm-execution accepts a zoned period, and report which period definition the study uses, identical in every arm.
7. Encounter dedupe correctness: kept and dropped Encounter agree on period and type for every merge.
8. Deceased patients: patient-level check that the engine admits no 2026 denominator entry for patients who died before the period.
9. Per-component delta machinery exercised on direct vs arm A as if arm A were a defect condition; only the procedure-based exclusion row may be non-zero. PASSED 2026-12-14 (evidence/checklist_item9_delta_controls_2026-12-14.md: identical arms exact zeros on both measures; the rule-2-only structural arm moves DENEX -121 and NUM +85 only).
10. Second measure (CMS2) through the same chain as far as the minimal generator supports it. CLOSED 2026-12-15: CMS2 was replaced by CMS122 (2026-12-10), which went through the full chain and passed gate 1 (2026-12-13) and the re-implementation gate; the item's purpose (a second measure end to end) is met by CMS122.
Status 2026-12-08: items 1, 3, 4, 5, 6, 7, 8 passed at full scale (evidence/acceptance_checklist_status_2026-12-08.txt); item 4 after a design change (rule 1 retains components, panel hasMember, exact inverse); item 6 under the stated repeated-hour rule; item 5 strict = HAPI 2.3 default validation (structure and data-type syntax; not calendar validity or table membership); 2, 9 wait for the injector and delta code; 10 in session 6.

### Item 4.1, severity ladder (author decision 2026-12-10)
One rule for every rung. H1 is tested at 1%, 5% and 20% on the sign criterion, per measure, per component; magnitude is descriptive at every rung (three seed values, mean, patient-bootstrap interval, seed spread) and no magnitude hypothesis exists at any severity. Predicted in advance: seed spread is largest at 1%. Ladder: 1% rare fault, 5% degraded sender, 20% failing sender; author-set, calibrated to no feed. Justification on record (2026-12-13): the 1% dry-simulation intervals exclude zero on both measures (gate 3 for CMS165; the CMS122 grid of 2026-12-13), which is the fact behind one criterion at every rung.

### Stage 4b rule 3: encounter-diagnosis category for problem-list Conditions delivered in a visit context (receiver convention, author decision 2026-12-13 after independent review)

Finding that motivates it (evidence/cms122_v2_structural_loss_2026-12-13.md): CMS165 reads [ConditionProblemsHealthConcerns] union [ConditionEncounterDiagnosis] for its diagnosis (CMS165 CQL lines 42 to 44); CMS122 reads [ConditionEncounterDiagnosis: "Diabetes"] alone (line 55). Under the v2-to-FHIR mapping this converter implements (the FHIR R4 4.0.1 Condition resource's own HL7 v2 mapping, section 9.2.7.3: clinicalStatus from PRB-14, verificationStatus from PRB-13, category 'problem' if from PRB-3 and 'diagnosis' if from DG1 in a PV1 message; the HL7 V2-to-FHIR IG v1.0.0 carries a DG1-to-Condition map and no PRB map), PRB becomes a problem-list Condition and DG1 an encounter diagnosis without a clinical status; a chronic condition delivered by either v2 route is therefore invisible to CMS122 (engine: no status IPP 0; problem list only IPP 0; both categories with the delivered status IPP 1). Two CMS measures in the same QI-Core edition disagree about whether a problem-list chronic condition counts.

The rule. The receiver applies a stated convention, departing from the base specification's segment-to-category default ('problem' if from PRB-3): a Condition delivered as a problem (PRB) is additionally classed as an encounter diagnosis when, and only when, (a) Condition.encounter was set by the converter from the delivering message's PV1 (the clean arm transports the encounter the source records for the problem, in the PPR PATIENT_VISIT group) and (b) clinicalStatus arrived from PRB-14. The encounter-diagnosis category is added as a second category; problem-list-item is kept; never replaced. Status, verification status, onset, abatement and code are untouched, always as delivered. If PRB-14 is absent nothing is added. Deterministic, invertible (the converter never writes both categories, so the inverse removes encounter-diagnosis wherever problem-list-item is present), identical in every arm, counted per bundle (rule3_applied), never conditioned on a defect. R step.

What it asserts and what it does not: "completed" on a Procedure (rejected 2026-12-08) asserted a fact the message never carried. The encounter-diagnosis category asserts that the condition was recorded in the context of a visit, and that is in the message when the PRB arrives with the visit (PV1-19) and the converter sets Condition.encounter to it; what the rule overrides is the base specification's category default, not a fact.

Reporting. Methods states: that the FHIR R4 Condition v2 mapping assigns 'problem' to a Condition from PRB-3 and 'diagnosis' to one from DG1, that the V2-to-FHIR IG v1.0.0 maps DG1 without a clinical status row and has no PRB map, and that this converter writes no clinical status for DG1; that the receiver therefore applies the convention above; and that results under the specification's own mapping are reported as the CMS122 structural-loss row (IPP 0 of 1433, run cm2, 2026-12-12). Called a receiver convention throughout, never a fix. Defect deltas are differences within arm A; no defect class acts on the diagnosis category, so rule 3 moves the baseline, not the deltas. Pre-freeze apparatus change, trigger: IPP 0 of 1433 on run cm2. Proof: CMS122 gate 1 rerun, expected 1433/1433/34/343, routes 0/2/341, CMS165 unchanged; the CMS122 dry grid of 2026-12-13 is the prediction the v2 grid is checked against.

## Step 3 decision and freeze gates (2026-12-08)
Author decision: GO with conditions (evidence/step3_decision_2026-12-08.md). Step 4 build proceeds. The freeze tag is not set until each gate below
has a pass recorded in evidence/: (1) clean round-trip control rerun on the full generator, pass/fail at component level, every difference named and on
no defect-class path [PASSED 2026-12-10: 22,481/22,481 identical to direct, 0 differences, inverse PASS; evidence/gate1_pass_2026-12-10.md]; (2) independent re-implementation of the CMS165 populations from the measure narrative reproducing the Synthea-direct counts [PASSED 2026-12-08: 2513 / 245 / 1470, 22,481/22,481 identical; evidence/gate2_reimpl_cms165_2026-12-08.md];
(3) the 5% reference redefined as an expected effect by dry injection on Synthea-direct FHIR, and the 1% arm's resolvability settled by the power
calculation [PASSED 2026-12-08: 5% expected effect -3.34 pp, baseline 0.09 of it; 1% resolvable on all three seeds, reported as mean with range, sign and existence only; evidence/gate3_dry_null_2026-12-08.md]; (4) coverage matrix completed; (5) stage 4b rule 2 declared a receiver policy in Methods and arm B's reporting decided.
Post hoc change, conservative direction: NO-GO trigger 2 is applied at component level for the gate, not at rate level.

## Stage 4d: clean side channel for exclusion-bearing resources (option D, author decision 2026-12-08; draft for v1.9)
Why. Through the v2 route, procedure-based exclusions cannot fire: the V2-to-FHIR IG leaves Procedure.status to the implementer, both converters
examined write "unknown", and CMS165 requires "completed" (evidence/esrd_exclusion_path_2026-12-08.md). Writing "completed" would infer a fact the
message does not carry. The study therefore models the route real receivers use for this data (claims and clinical documents) as a declared side channel.
What it carries. For each patient, the following resources are taken from the Synthea FHIR record and merged into the assembled bundle after
conversion and before stage 4c: Procedure; MedicationRequest; ServiceRequest; DeviceRequest; Observation with codes in the hospice, frailty,
housing and palliative direct-reference sets (45755-6, 98181-1, 71802-3, 71007-9) and the "Frailty Symptom" value set; Coverage (SDE only).
Everything else (Patient, Encounter, Condition, blood-pressure and other vital-sign Observations, screening Observations for CMS2) travels the v2 route.
Rules. The list is fixed here before freeze, identical in every arm and every condition, and never conditioned on a defect. Side-channel resources
are attached by the Synthea patient id to the assembled patient whose stage 0 identity resolved to that id. Counted per patient and reported as a
diagnostic (Block D of the registry). Invertible: delete what stage 4d added.
Interaction with defects. Side-channel resources are never modified by the injector. Identity defects (missing DOB, duplicate merge or split) act
on them exactly as on a real receiver: a patient whose identity fails to resolve, or resolves to another patient, loses or gains the side-channel
resources that belong to that identity. This is the only path by which H1's exclusion component is tested; prespecified.
Reporting. Methods state the side channel in one paragraph; the structural-loss result row records that procedure code, date and status do not
reach the measure through the v2 route via either converter examined. Arm B carries the side channel too, so its 100% denominator loss remains a
pure encounter-type effect.
Open before build. Whether CMS2's follow-up resources (referral ServiceRequest, follow-up Procedure, depression MedicationRequest) travel the side
channel (same reasoning applies to Procedure status) or the v2 route (ServiceRequest and MedicationRequest do convert with status from ORC-5);
decided at checklist item 10 with a probe, not assumed.

### Stage 4d join rule (specified 2026-12-10, before the test; independent review addition)

The side channel may join on nothing the v2 route did not deliver. The lookup key is the patient identity as the converter and the stage 0 linkage reconstructed it: the set of MRN values carried by the assembled Patient (PID-3 of the surviving record, plus any prior identifier absorbed through an A40 merge via MRG-1). It is never the Synthea patient id, never the folder name the generator wrote, and there is no fallback to the source MRN when the reconstructed one is missing; such a fallback would resurrect an exclusion for a patient the defect was meant to break. A Synthea source bundle is attached only when one of its identifiers equals one of the reconstructed MRN values; otherwise the side channel adds nothing and the diagnostics count the miss.

Status of the code at the time of writing: scripts/assemble_patient.py keys the lookup on the folder MRN (the source identity), which violates this rule. It is changed to the rule above before the proof cases run, and the change is logged as a pre-freeze apparatus change with this section as its reason.

Four proof cases, one patient each, expectation written before the run; all four must match for H1's exclusion component to be declared live:
1. Clean control: side-channel resources attach; DENEX for the patient equals the direct run.
2. Missing DOB (PID-7 blank): MRN survives, so the resources still attach; the exclusion path is rate-neutral to the DOB class and the predicted-direction table says so.
3. A40 merge (two source patients, one surviving MRN, MRG-1 carries the prior MRN): both source patients' side-channel resources attach to the surviving Patient.
4. Split (one source patient whose messages carry two MRNs): resources follow the fragment that carries the original MRN; the other fragment gets no side channel and loses the exclusion.

If case 2, 3 or 4 fails, the exclusion component is dropped from H1 before the freeze, with the failing case as the reason; it is not left to be found as a null result afterwards.

Gate 1 reading, added 2026-12-10: under option D the DENEX match in gate 1 is partly by construction, because exclusion-bearing resources never travel the v2 leg; the evidence gate 1 carries for the v2 route is DEN 2513/2513 and NUM 1470/1470. Arm B and a rule-2-only arm remain structural-loss rows and are not retired by gate 1.


## H3 pricing design (prespecified; author decisions 2026-12-13 18:15 and 2026-12-15 18:40; consolidated here 2026-12-15 before the tag)
H3 is descriptive: the same rate change is placed on three benchmark tables
and reported in three output tiers; it carries no pass criterion.
- Benchmark tables, one pricing model, one table per measure:
  historical eCQM deciles; flat MIPS CQM cut points; and the ACO column on
  the flat benchmark under the Medicare CQM collection type for Quality IDs
  001 (CMS122) and 236 (CMS165) from performance year 2026, codified at
  42 CFR 414.1380(b)(1)(ii)(F)(2) by the CY2027 PFS final rule (91 FR 70992;
  finalization page 71355, amendatory text page 71692; references/verified.md).
  The inverse flag for CMS122 is hand-checked
  (evidence/inverse_flag_hand_check_2026-12-14.md). Decile placement by
  scripts/benchmark_decile.py.
- Output tiers, kept apart in every table: observed (population counts and
  rates per component); modelled MIPS (decile and measure points on each
  table); illustrative dollars (statutory adjustment and historically realized
  adjustment from the QPP Experience Report public use files; four practice
  sizes, amended 2026-12-17 from "three practice sizes equal to the PUF strata":
  the bands of the 2023 QPP Experience Report (solo, 2 to 15, 16 to 99, 100 or
  more clinicians; Table 3a) reconstructed on the 2024 public use file's
  clinician-count field, because the 2024 At-a-Glance release reports only two
  bands (solo, and 15 or fewer); the 2023 report's mean adjustments per band
  (Table 30a) are context only and enter no computation; sources stamped in
  references/verified.md before the tag).
- Methods states that the CY2027 rule applied the flat benchmark to CY2026
  retroactively, that the paper models the rule as finalized at the time of
  writing, and which collection type the modelled ACO reports (an ACO
  reporting eCQMs sees the historical table).
- The severity ladder is item 4.1 above; the tiers are not severities.

## Observed before the tag (written 2026-12-14; frozen at the tag)
Everything below was seen on real runs before the freeze tag. None of it is a study result; the direction table (2026-12-13) and item 4.1
(2026-12-10) predate the injected runs, and no rule, cell prediction or analysis choice was changed after any of them.
- Dry grids on Synthea-direct FHIR (gate 3, CMS165, 2026-12-08; CMS122, 2026-12-12): null value at 1%, 5%, 20% on seeds 1 to 3; apparatus calibration.
- Structural arms (2026-12-13): arm B (realistic PV1-4), rule-2-only, SPM-absent ORU; prespecified rows, reported as such.
- Pilot (2026-12-13): NV at 5%, seed 99, IPP scope; apparatus (timing and end-to-end check).
- Subset-equals-full check (2026-12-14): every class at 20%, seed 1, bundles compared, nothing scored.
- Splice gates (2026-12-14): DOB, NEG, SPL, MRG, TZa, TZb at 20%, seed 1, scored on both measures (the counts are in
  evidence/splice_gates_2026-12-14.md). Seed 1 is therefore an apparatus seed, not a core seed (protocol/seeds.md, amended 2026-12-14: core seeds 2, 3, 4), so no core cell was observed before the tag.
- Checklist item 9 (2026-12-14): direct vs clean arm and clean arm vs rule-2-only arm through the delta machinery.
Nothing was run on seeds 11, 12 or the holdout population.

Appended 2026-12-16 (second converter, before the tag): c2-shipped full-stream structural row observed (IPP 0 on both measures; 4,319 of 22,481 patients with no record; 385,700 of 513,875 messages untemplated); c2+ clean-arm gate run 1 observed (CMS122 identical to c1; CMS165 IPP and DEN identical, DENEX 213 vs 245, 32 pregnancy exclusions not carried, traced to PRB-9 unmapped in the author template, corrected); run 2 passed (both measures identical to c1, 22,481 of 22,481 patients). R-step counts on the full stream recorded. These are clean-arm observations; no injected cell was read.
Appended 2026-12-17 (second converter, before the tag): MRG under c2+ is a structural row. The shipped ADT_A40 template writes a Linkage and no Patient, so the receiver, which joins records only on shared identifiers and Patient.link, never sees the merge (evidence/a40_probe_2026-12-17.txt). Prediction: every patient of the three MRG streams identical to the c2+ clean arm; reported in the structural-rows table. The other five classes stay H5 comparison rows.
Appended 2026-12-17 (second converter, before the tag), all clean-arm or probe observations, no injected cell read: the field-for-field table of the author template against the first converter's Condition mapping found PRB branches the clean stream never reaches unmapped in v2; template v3 pinned, 17 branch probes with 198 fields equal (evidence/c2_field_table_2026-12-17.md, evidence/prb_branch_probes_2026-12-17.txt); c2+ clean gate run 3 on v3 identical to the first converter on both measures, 22,481 of 22,481 patients, inverse exact, 96 min per stream (evidence/c2_clean_gate_plus_2026-12-17.txt); determinism, 0 bytes different (evidence/c2_determinism_2026-12-17.txt); clean-arm difference inventory with two converter conventions that move no population (evidence/c2_inventory_clean_2026-12-17.md, evidence/c2_dst_pairs_2026-12-17.txt); the c2+ injected-run runner rehearsed on the mini arm, null value, 20%, apparatus seed 1 (evidence/c2_runner_mini_test_2026-12-17.txt); the five behaviour probes (evidence/c2_behaviour_probes_2026-12-17.md); the three converter structural rows under c2+, identical to the first converter's (evidence/structural_arms_c2_2026-12-17.md); the two-zone probe (evidence/c2_zone_probe_2026-12-17.txt); the null-value and missing-birth-date probe (evidence/c2_nv_dob_probe_2026-12-17.txt). Order of work: the c2+ clean gate (item 4 of the order) ran before the behaviour probes and structural rows (items 1 and 2), because the H5 amendment of 2026-12-15 moved the gate before the tag; items 1 and 2 were committed before the tag and before any grid cell exists, which is what the order protects.
The second converter's gate records: evidence/c2_clean_gate_shipped_2026-12-15.txt (c2-shipped), evidence/c2_clean_gate_plus_2026-12-15_run1.txt (c2+ run 1, the PRB-9 omission), evidence/c2_r_steps_mini_2026-12-15.md (R steps on the mini arm).
The first clean-clone dry run (2026-12-15, apparatus: bundles rebuilt from the eCQI packages, test-case decks, converter probes and the injector inversion on the dry stream; no study stream run): evidence/dry_run_fresh_clone_2026-12-15.txt. It is repeated from a clean clone of the commit to be tagged, as the last check before the tag.
Every other file under evidence/ dated before the tag is an apparatus check, probe reading or gate record named in its own section; the list above names the runs of the pipeline on injected or structural streams. evidence/INDEX.md lists every evidence file with its title (generated by scripts/prefreeze_audit.py).

## Retention of scoring output (rule of 2026-12-12)
Every scoring run writes the population counts, the per-patient population membership (results/raw/score_<label>/per_patient.json) and the
summary tables. The raw fqm-execution MeasureReports (about 4.5 GB per full-population run) are hashed to raw.sha256 and removed, except for
confirmatory runs (holdout seeds, holdout population; --keep-raw), whose raw reports are kept and deposited with the release. Direct-scoring raw
reports of the core clean arm (CMS165, CMS122) are kept until the tag.

## Second converter arm (H5), prespecified 2026-12-15 (author decision: run, not cut)
Naming: in this section and the registry, "c2" names the second converter and its own probes, gates and R steps; the run rows, and every table and figure in the paper, use "c2+", the arm defined by the amendment of 2026-12-15 below (shipped templates plus the pinned author PPR_PC1 template).
Hypothesis (Proposal v1.6 addition 2, unchanged): the defect price list depends on the converter. Criterion: a class whose sign (component
delta direction) or decile differs between the two converter arms on all three seeds is converter-dependent; the count of such classes is
the result, per measure.
Second converter: microsoft/FHIR-Converter (Liquid templates for HL7 v2), read from source at commit 5af2dcf on 2026-12-08
(evidence/converter_c_probe_reading_2026-12-08.md); the version run is pinned in the pins table at install, before the tag, and never
changed after. Its wrapper lives in tools/ beside the first converter's and adds no mapping logic.
Second arm (label c2+, as amended 2026-12-15 below: the shipped templates plus the pinned author PPR_PC1 template): the same clean message stream (cm5's messages), converted by the second converter, assembled by the same receiver
under the same conventions. Where the second converter's output needs a representation step the first did not (for example its own
code-system names or encounter forms), the step is an R step by the same rule (representation, never a fact; deterministic; counted;
identical in every arm), written down in methods-conventions.md with its count before any defect row runs. The second arm must pass its own
clean round-trip gate (direct scoring reproduced on both measures, every difference named, inverse exact) before any defect row.
Rows: the six core classes at 20% on seeds 2, 3, 4, scored on both measures: 18 streams, 36 registry rows (IDs with suffix -c2, which denotes arm c2+: 30 H5 comparison rows and 6 MRG rows prespecified as structural, decisions-log 2026-12-17 12:35), scored on
the full population (no splice gates on the second arm; full scoring at about 20 min per stream is cheaper than gating). Co-occurrence,
TZa and the negative control are not run on the second arm. Holdout seeds are not used on the second arm.
Reading: for each class and measure, the component-delta signs and the decile placement on the historical eCQM table (the criterion's one
table, prespecified; the flat MIPS CQM and ACO tables reported descriptively) on the two arms at each seed; converter-dependent if sign or
decile differs on all three seeds. Reported as a count with the table; no pass clause. Beside the criterion, a descriptive magnitude
comparison at 20%: the ratio of c2+ to c1 component deltas with a paired patient-cluster bootstrap interval, because converter dependence
can appear as a halving of an effect with no sign change.
Pins beyond version and commit (recorded at install, before the tag): the checksum of the template directory actually used; the
message-type templates invoked (ADT_A01, A03, A04, A08, A40, ORU_R01, PPR_PC1, as the clean stream needs); the code-system lookup file;
the runtime (container image digest or .NET version).
Order of work on c2, each step before the next and logged: (1) the five behaviour probes repeated on c2 (PV1-4 system, PRB category and
status, PR1 status, Observation category with and without SPM-4, A40 handling), results in evidence/; (2) the three structural rows as clean
streams on c2 (arm B-c2, native chronic-diagnosis-c2, SPM-absent-c2) beside c1's, which is where the converter-versus-layer answer lives;
(3) c2's R steps, the minimum set that passes its clean gate, designed against the clean stream and the probes only, written in
methods-conventions.md with counts; (4) the clean round-trip gate; (5) a c2+ direction table, the same predictions as c1 unless a probe gives
a reason to differ, with the reason named; (6) the 18 defect streams. Order protection: no c1 grid result informs c2's R-step design or its
direction table; no c2+ defect row runs before the gate passes and the R steps are logged, the order c1 followed. Visible in the record,
not only asserted: c2's probes and structural rows are run and committed while the c1 grid runs and before any grid cell is read; the grid
runner writes its output to disk unread, and the decisions log records that the first read of any c1 grid cell came after the c2 probe
commit. c2's determinism check (the clean stream converted twice, output canonically identical) and its conversion timing are measured in
the same daytime slot as its clean conversion, before any c2 gate, so that a slow or non-deterministic converter is known before the c2+
rows are scheduled. c2+ rows are scored on the full population (no shortcut), so no splice gate is needed on c2+.
The R-step difference is itself an H5 result: the diff between the two arms' R-step sets is reported as "the conventions each converter
forces on a receiver", so that a receiver difference is a stated finding rather than a confound. Optional, one hour: the H4 validator
sample on one c2+ class, to say whether "invalid but right" is converter-specific.
Order and cost: after the core grid and the holdout; about 15 to 25 hours of the author's attention and 20 to 30 hours of machine time
(protocol/run-plan.md section 4); the submission date moves to about 2026-12-30 to 2027-01-02 (decisions log 2026-12-15).

### Amendment 2026-12-15 (before the tag): second converter cannot read the problem-list path as shipped
Observed 2026-12-15: the stream is about three quarters PPR^PC1 messages (385,700 of 513,875; corrected 2026-12-17 from "two thirds") carrying PRB
segments (559 of 833 in the mini arm); microsoft/FHIR-Converter at 5af2dcf has no
PPR_PC1 template and no PRB handling; ADT^A04 carries DG1 in about a quarter of
messages (13 of 50) and the ADT_A04 template maps DG1; under receiver rule 3 the
first converter's PRB Conditions supply both measures' initial populations. As
shipped, the second converter reaches an initial population from DG1 alone.
Author decision (after independent review):
1. The shipped-only conversion is run once as a structural row, "c2-shipped", and
   reported as the headline H5 finding.
2. The H5 grid runs on arm "c2+": the shipped templates plus one author-written
   PPR_PC1 Liquid template, written before the tag with its date and SHA-256
   recorded in the pins and unchanged after, built from the FHIR R4 Condition v2
   mapping and mirroring field for field what the first converter's Condition
   mapping produces (PRB-3 code, PRB-7 onset, PRB-14 clinicalStatus, PV1-19
   encounter, subject from PID, and the same category marking so that the
   receiver can recognise PRB origin).
3. Pre-tag gate: the c2+ clean arm's IPP, denominator, exclusions and numerator
   for both measures reported beside c1's, the gap stated as a result; and
   receiver rule 3 must fire on c2+ Conditions as it fires on c1's (it keys on
   PRB-origin Conditions delivered with the visit's PV1 and a PRB-14 status),
   the gate output stating "rule 3 applied to N Conditions" for both arms.
4. No class edits a PRB field; the receiver time-zone class affects PRB-7
   interpretation identically in both arms, and the identity classes act on PID
   in PPR messages in both arms through the same join rule.
5. The arm is named c2+ everywhere, never "the Microsoft converter".
6. Considered and rejected: feeding c1's PRB Conditions into c2 bundles, which
   mixes converters inside one arm.
Fallback if the template cannot be made to work: H5 restated as descriptive
(shipped converter's initial population beside c1's; the six classes run on it
without the converter-dependence criterion), logged as a deviation.

## H4 validation design (stage 6, written 2026-12-14 after validator integration; to be confirmed before the tag)
Validator pinned: HL7 FHIR validator 7.0.10 (built 2026-12-09, sha256 ffbde7e60e6a949a...), tools/validator/validator_cli.jar (not tracked;
scripts/run_validator.sh), terminology server off (-tx n/a: value-set membership is the measure engine's job, not the validator's here).
Findings on the clean arm (five-bundle sample, evidence/validator_integration_2026-12-14.md): (1) every clean bundle fails validation at every
level, for converter conventions present in all bundles (unknown ibm.com/fhir/cdm extensions, fullUrls that are not valid UUIDs, relative
fullUrls, the side channel's conditional Location references); (2) the stage 4c QI-Core profile tags make the validator fetch QI-Core profiles
on its own, at the newest version, so "no IG loaded" is not a base-R4 level; (3) timing about 1 s per bundle after warm-up plus 10 to 15 s of
package loading per invocation, single-threaded.
Design that follows:
- Three levels made by construction, not by flags. Level 1 (base R4 4.0.1): meta.profile removed from every resource, no IG. Level 2 (US Core
  6.1.0): meta.profile rewritten to the US Core 6.1.0 counterpart of each stage 4c tag, -ig hl7.fhir.us.core#6.1.0. Level 3 (QI-Core 6.0.0):
  the tags as scored, with version-specific profile URLs (|6.0.0) and -ig hl7.fhir.us.qicore#6.0.0, so nothing is auto-fetched.
- Detectability is differential: a defective bundle is "caught at level L" when it carries at least one error (severity error or fatal) at L
  that its clean counterpart does not carry, issues compared by message text and element path with converter-minted ids masked. The
  converter-origin errors common to both cancel. Warnings are reported but do not count as caught.
- Prespecified reduction (2026-12-14, reviewer agreed): the proposal's "every defective bundle at 20%" is about 33,000 bundles, with their
  clean counterparts, at three levels, about 55 h at 1 s per bundle. Instead, per class at 20% on core seed 2, a fixed random sample of 300
  defective bundles with their clean counterparts, drawn with seed 20261208 from the touched identity-group closure, stratified by measure for
  the OBX-field classes (150 from each measure's IPP subset) so both measures are represented; the sampled ids are written to the registry
  before any validation run. H4's criterion is categorical (a class is caught at a level or it is not); 300 bundles bound a zero at under 1%
  and a 50% rate at about plus or minus 6 points. The report per class: share caught at each level, first level at which it is caught, and
  the cross-tabulation against "moves the score by one decile or more" from the grid.
- Pass criterion (v1.8, kept by the author 2026-12-17): H4 passes if at least one class is undetectable at base FHIR R4 4.0.1
  (no differential error at level 1) while moving the score by one decile or more on the historical eCQM benchmark table.
- Controls before the runs: two positive controls, one hand-made defect that must be caught at level 1 (a malformed date) and one caught only
  at level 3 (a QI-Core must-support element removed), each verified once; and one negative control, 300 clean bundles validated against
  themselves at every level, whose differential must be zero, so that the method is shown to produce nothing on nothing.
- Validator errors common to every clean bundle are a result row in their own right, split by origin: converter-origin (the converter's
  extensions and fullUrl form) is the finding, that the clean round trip through this converter is not valid FHIR by the official validator and
  scores identically to the source; assembler-origin errors (the receiver's and side channel's own forms) are changed before the tag where cheap,
  the negative control rerun, and otherwise reported separately as apparatus, never folded into the converter's count. Origin is assigned by
  test: an error kind present when the raw per-message converter output is validated is the converter's; one that appears only after assembly
  is the receiver's (evidence/validator_error_origins_2026-12-14.md; attribution closed 2026-12-15 in evidence/validator_origin_attribution_2026-12-15.md:
  after three receiver changes the receiver's only remaining kind is the Patient fullUrl form; one kind is the validator's reference-target
  handling in collection bundles, shown by validating the resource alone).

## Pins, second converter (recorded 2026-12-15 before the tag)
- microsoft/FHIR-Converter, commit 5af2dcf72317fe2d9bbf35602b29c631854c044a (2026-11-06), CLI version string 1.0.0+5af2dcf7; built from source with .NET SDK 8.0.428, runtime Microsoft.NETCore.App 8.0.34, target net8.0; clone under tools/fhir-converter (gitignored; rebuilt from the commit).
- Shipped Hl7v2 template directory: 916 files, sha256 (sorted per-file sha256 list, hashed) prefix b1abbd0fb1651482; root templates invoked: ADT_A01, ADT_A04, ORU_R01 for the shipped set; PPR_PC1 absent as shipped (H5 amendment 2026-12-15).
- Code system map: data/Templates/Hl7v2/CodeSystem (shipped, unchanged).
- Invocation: dotnet <CLI> convert -d <template dir> -r <root template> -i <folder of messages of that type> -o <output folder>; one call per message type; mini arm 274 messages in 7 s wall (2026-12-15).
- Author PPR_PC1 template: tools/c2_templates/PPR_PC1.liquid. Versions, all before the tag: v1 written 2026-12-15, sha256 32e4f3685fd5d275702becb242e4cf1682e7754032015595280791913718a4f0 (superseded: PRB-9 not mapped, found by the clean-arm gate trace, 32 pregnancy exclusions not carried); v2 2026-12-16, sha256 ce2b3909e72dfad86ac6ad7903e0ea1b858a4cdd15fb7b54350617c9864c23fb (superseded: field-for-field table of 2026-12-17 found PRB branches the clean stream never reaches unmapped); v3 2026-12-17, sha256 e6e96e6946e754e250f3ced19461ed6a01033c7bd02fd73ecfc3d0c5a709d824, PINNED: root template for PPR^PC1 using the shipped Patient and Encounter partials and id rules, one Condition per PRB mirroring every PRB branch of the first converter's Condition.yml (evidence/c2_field_table_2026-12-17.md); empty fields left out; dates use the shipped templates' date call. Probed on 17 branch probes (198 fields equal to the first converter; v2 differed on 11) and gated on the full clean stream (identical on both measures). At run time the shipped directory is copied to a temporary directory and this one file added; no shipped file is modified (shipped checksum unchanged). Unchanged after the tag.
