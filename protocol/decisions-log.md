# Decisions Log (date | change | reason)
2026-11-04 | Measure 370 dropped, CMS165 substituted | KT1: 0 depression Conditions, no PHQ-9 remission patterns in default Synthea
2026-11-04 | Measure editions set to FHIR dQM packages CMS2FHIR-v1.0.000, CMS165FHIR-v1.0.000 | QDM editions not executable on fqm-execution
2026-11-05 | Novelty claim narrowed to cross-layer chain | Johnson et al. 2017 identified as closest prior work
2026-11-16 | Repo created; Paper 1 process rules adopted into Proposal v1.5; holdout seeds not generated until confirmatory stage | see chat record

## 2026-12-06
- GO on step 2 (de-risking) given by the author; GO on the full study deferred to step 3 (round-trip number from item 2.6).
- Scope per Proposal v1.7 (Claude Doc): all five defect classes core; cut order third measure, co-occurrence, second converter; co-occurrence pair = code-system swap plus missing DOB; H2 descriptive; H4 graded at base R4 / US Core / QI-Core 6.0.0; ACO dollars framing conditional on author reading the CY2026 PFS final rule; population sized by a pre-freeze power calculation; seed = injection seed on one fixed population, one holdout population.
- Item 2.1 closed: 1-of-36 mismatch is unpinned value-set expansion, not the engine (evidence/diff_diagnosis_2026-12-06.txt). Value sets will be expanded under a pinned VSAC manifest; earlier 35 passes are provisional until re-run.
- Repository restructured into docs/ protocol/ scripts/ evidence/ results/; history preserved; tagged prefreeze-baseline-2026-12-06. No amend, no force-push, tags never moved.
- Independent timestamping (OSF registration, Zenodo deposit, public hash anchor) scheduled for the freeze tag, item 4.9.

## 2026-12-07
- Item 2.1 closed in full: CMS2FHIR 36/36 official test cases match under VSAC manifest ecqm-fhir-update-2025 (also 36/36 under ecqm-update-2025-05-08 and ecqm-update-2026-05-14). Pin = ecqm-fhir-update-2025, the FHIR dQM program's release. Bundle built by scripts/build_bundle.py (15 value sets: 12 population logic + 3 supplemental data elements); runner scripts/run_testcases.py. The 2026-11-16 result of 35/36 with default expansions is superseded.
- Observation: default $expand and manifest $expand differed in 8 of 12 population value sets; expansions must always be manifest-pinned.
- Item 2.3 closed: engine pinned at fqm-execution 1.8.6 / Node v26.13.1. CMS165FHIR bundle (33 value sets) built under the pinned manifest and executes without error.
- Finding: ONC CQM-8399 posted test decks only for CMS2, CMS506, CMS986, CMS996 (per the posted guide). CMS165 has no CMS answer key. Decision: author an author-authored CMS165 verification deck derived from the published population logic (new item 2.2b), label it as such in protocol and Limitations; add the asymmetry to the risk register. Same applies to CMS130 if admitted as third measure.
- Checkpoint 4 reads: CMS165 executes under pinned manifest and engine; verification deck pending (2.2b).
- Item 2.2b closed: author-authored CMS165 verification deck (tests/cms165_deck, 16 cases, scripts/make_cms165_deck.py) 16/16 MATCH at the pinned engine and manifest (evidence/testcases_cms165_author_deck_2026-12-07.txt). Label everywhere: derived from the published CQL by the author, not CMS-validated; shared misreadings would be invisible.
- Finding (deck case C15, confirmed from CQL): CMS165 reads blood pressure only as a US Core BP panel Observation with systolic and diastolic components. Two separate Observations score numerator 0. An OBX-per-value v2 conversion produces the split form. Session 4 must decide, before the minimal generator is written, how the panel form is produced in the round-trip (generator-side emission the converter preserves, or a documented post-converter assembly step applied identically to clean and defective arms). Pre-register whichever is chosen.
- Session 4 part 1 (2026-12-07, evening): Synthea pinned (Paper 1 commit d9d07a6e, jar sha in evidence/synthea_pin_2026-12-07.txt); 20,000-patient population launched by scripts/gen_population.sh (seed 20261207, reference date 2026-12-31, Virginia, FHIR only, 3-year history). Converter wrapper tools/v2fhir (LinuxForHealth 1.0.19, explicit zone). Findings and decisions in evidence/converter_structure_2026-12-07.txt: chronic problems as PPR/PRB; stage 4b = BP panel assembly + encounter-type code-system repair, rule "repair representation, never infer a fact"; two round-trip arms (A repair, B realistic PV1-4); engine flag --trust-meta-profile false pending deck re-run. Study framing must state which measure facts the v2 channel carries and which it cannot.
- 2026-12-07 (late): generator and defect-model revisions after a practice-knowledge review (general professional experience, public standards; no site data): A04/A08 not A01; two diagnosis routes (ICD-10 DG1 realistic, PRB instrument); no offsets in the clean arm with receiver zone pinned, timezone defect = wrong receiver assumption; stage 0 identity resolution with "dropped before conversion" outcome; defect class 5 = silent PID-3 change primary, A40 secondary; code-system swap in three sub-forms; Arm B PV1-4 empty; strict HAPI parse pass rate reported; converter-introduced row; normalization rule tightened (deterministic, invertible, identical; R/I labels). Verified tonight: converter template list, Observation date sources OBX-14|OBX-19, I10 in the pinned hypertension expansion. Not yet verified: Microsoft FHIR-Converter behaviour (test when the H5 arm is built); literature leads (session 12). Dual-dollar reporting: main text realized, statutory in appendix, decided at pricing design.
- 2026-12-07 (late, session 4 part 2): population confirmed (19,988 alive, 2,493 deceased). Engine flag --trust-meta-profile false withdrawn (misclassifies every Observation as BP on realistic records); replaced by stage 4c profile tagging (R step). Sample of 400: direct IPP 51/DEN 51/DENEX 4/NUM 29; round trip arm A 51/51/2/31, 398/400 identical at patient level, 2 differences = procedure-based exclusions not carried by the minimal generator; arm B IPP 0 (predicted). Pre-freeze apparatus acceptance checklist (10 tests) added to PROTOCOL.md; principle: expectation written first, no inference where a test is possible.

## 2026-12-08 (session 4 part 2(b), overnight full runs read)
- Full population scored both ways (22,481 patients): direct CMS165 IPP 2513 DEN 2513 DENEX 245 NUM 1470; round trip arm A IPP 2512 DEN 2512 DENEX 122 NUM 1557.
  22,357 identical; 123 differ only on the DG1 exclusion path (expected, DG1 Condition has no clinicalStatus); 1 patient lost IPP.
- The 1 lost patient is explained and fixed: onset carried date-only in PRB-16 on the last day of the first-half window; the engine evaluates the
  period in UTC and drops the uncertain overlap. Verified with seven engine variants (evidence/onset_precision_2026-12-08.txt).
  Decision: generator carries DG1-5, PRB-16, PRB-9 at source precision (seconds). Rule: the clean arm transports every precision the source has.
  Proven on the patient (round trip IPP 1). Full arm A rerun follows with the expectation written in the evidence file.
- Apparatus fact recorded: fqm-execution evaluates the measurement period in UTC. Same in both arms, so differences are unaffected; absolute
  counts depend on it. Added to the acceptance checklist zone/DST item.
- Candidate defect noted, not added to scope: precision truncation of onset dates.

## 2026-12-08 (session 4 part 2(b), acceptance checklist)
- Item 3 closed at full scale (evidence/roundtrip_full_2026-12-08.txt). Item 8 closed (evidence/deceased_check_2026-12-08.txt: 2,397 pre-period deaths, none in IPP in any arm).
- Item 4 design change (option A, author decision): stage 4b rule 1 no longer replaces the two component BP Observations; it retains them and adds the
  panel with hasMember references. Reason: as built, the panel carried neither the original ids nor the converter identifiers, so no inverse existed
  and item 4 would have failed at the freeze. The inverse is now "delete what rule 1 created, drop 4c tags, drop rule 2 systems" (scripts/invert_normalization.py),
  checked against a stage-0 bundle written by assemble_patient.py. Expectation before the rescoring: per-patient CMS165 membership identical to full2 arm A
  for all 22,481 patients (a retained component is tagged qicore-simple-observation, which CMS165 does not read).
- Item 1 wording corrected before reading the result: converter output carries run-specific resource ids and a process-timestamp extension, so two runs
  cannot be byte-identical. The identical-path control compares (a) per-patient population membership and (b) assembled bundles in a canonical form that
  strips generated resource ids, references to them, fullUrls and the converter's process-timestamp extension. Everything else must be identical.
- Items 2 and 9 remain open until the injector (sessions 9 to 10) and the delta machinery (session 11) exist; item 10 in session 6; items 5, 6, 7 this session.
- Item 5 closed (strict parse 500,961/0; field fidelity all rows 0 mismatches). Boundary recorded: HAPI default validation checks structure and data-type
  syntax only. Candidate defect noted, not in scope: "structurally valid, calendar-invalid date" (20261399 passes the parser). Item 6 repeated-hour rule
  recorded; the converter resolves a no-offset wall clock in the fall-back hour to the first occurrence.
- Session 4 part 2(b) closed: checklist 1, 3, 4, 5, 6, 7, 8 passed at full scale; 2, 9, 10 open with stated reasons. Next: session 5, step 3 (GO or stop).

## 2026-12-08 (session 5, step 3)
- GO with conditions given by the author at 14:26 ET after a context-free independent review agreed. Numbers, the review's pushbacks and the five
  freeze gates are in evidence/step3_decision_2026-12-08.md and the protocol's new "Step 3 decision and freeze gates" section.
- Baseline rate delta +0.30 pp [-0.13, +0.72] (patient-cluster bootstrap, scripts/bootstrap_delta.py). Where it dies: Denominator Exclusions only
  (ESRD procedures 121, dementia medications 6, hospice services 2), engine statement verdicts on all 123 (scripts/where_it_dies.py).
- Wording corrected everywhere: the identical-path control is a determinism check (same code, same input), not independence.
- Item 4.3 additions: PR1, RXE/RXA, hospice encounters, PID-10, PID-22. Item 4.9a upgraded to a population-level re-implementation (gate 2).

## 2026-12-08 (session 6, gate 3 and item 4.1)
- Gate 3 PASSED by dry null-value injection on Synthea-direct FHIR, nine runs (1%, 5%, 20% by three seeds): expected effect at 5% is -3.34 pp;
  dose-response linear, 0.66 to 0.69 pp per percentage point of severity; baseline round-trip delta is 0.09 of the 5% reference
  (evidence/gate3_dry_null_2026-12-08.md; scripts/dry_inject_null.py, run_dry_grid.sh).
- Item 4.1 (power): population confirmed at 22,481 (no resize). The 1% arm supports sign and existence claims only (all three seeds exclude zero;
  between-seed spread about 45% of the mean); reported as three-seed mean with range; magnitude and pricing on 5% and 20%; H1 at 20% as written.
  Wording goes into Proposal v1.8 section 4.
- Proposal v1.8 draft written 2026-12-08 in the Claude Doc (rev 30): status, change log, 1% wording, stage table, population, step 3 decision, evidence rows, trigger note, new section 15 (normalization rules, checklist results, five gates, 4.3 additions, candidate defects, pins). PDF snapshot docs/Paper2_Proposal_v1.8_draft_2026-12-08.pdf (27 pages). v1.5 remains authoritative until the author accepts v1.8.
- Practice-knowledge review received 2026-12-08 (public standards and general professional experience only; anything site-specific in the
  reviewer's message is private context, not reused). Filed as leads in evidence/practice_leads_2026-12-08.md; nothing enters the matrix or the
  generator until probed. Lead P1 (PR1 code and date not mapped by the converter) could make the ESRD-procedure exclusions unreachable through
  arm A; session 7 opens with that probe and a decision among: rule 3 repair from source PR1-3/5 (representation repair, receiver policy),
  declare as structural loss, or weight the second converter arm. Lead S1 (PV1-4 is admission type, never a coded visit type in practice)
  goes into Methods: arm A is a best case; arm B is the realistic baseline.

## 2026-12-08 (session 7 opened: converter probes)
- 31 probe messages run; results in evidence/converter_probes_session7_2026-12-08.md. Converter's Procedure template carries no code or date
  (read from source at the pinned commit). ORU produces a ServiceRequest per OBR (converter effect, recorded). Code-system naming: CPTM and
  v3-rxNorm map, C4 and RXNORM become urn:id (clean arm uses the mapped names; the usual names become a code-system-swap sub-condition).
- Generator conformance error found and fixed: MSH-9.3 must be the message structure (A04 and A08 use ADT_A01); scripts/v2seg.py STRUCTURE map.
  Earlier runs unaffected in content (no grouped segments sent); confirmation rerun full4 launched with the expectation "identical to full2r".
- Independent review on the PR1 loss (context-free chat): A defensible under a bright line (IG-mapped elements only), after the C probe; add a
  rule-2-only clean arm; prespecify a structural-loss result row; consider option D (clean side channel for exclusion resources). Accepted as
  recorded in the evidence file. A vs D decided after the C probe (item 4.2, one hour, before anything else in 4.3).
- C probe, reading half (evidence/converter_c_probe_reading_2026-12-08.md): the second converter maps PR1-3/5 and FT1-25 to Procedure, maps
  PV1-4 as a full CWE, and recognises C4/RXNORM where ours recognises CPTM/v3-rxNorm; I10 goes to plain ICD-10. Second converter arm moves up
  the cut order (pre-logged rule applied). Run half and the A/D decision: session 8.
- ESRD exclusion path (evidence/esrd_exclusion_path_2026-12-08.md): all 121 match SNOMED 265764009 (and 33 also 70536003); the measure needs
  Procedure.status completed; the IG leaves status to the implementer (unknown if unclear); both converters write unknown. Rule 3 would need a
  declared status policy beyond the IG's own mapping. A vs D decided at session 8 open, with the reviewer's bright line and the IG's text both
  on the table. Prespecified structural-loss row extended to procedure status.

## 2026-12-08 18:04 ET: PR1 decision, option D (author)
- Decision D: exclusion-bearing resources (Procedure, MedicationRequest, hospice and palliative orders and assessments, DeviceRequest) are not
  sent through the v2 route. After conversion they are merged into every arm's bundle directly from the Synthea FHIR as a declared clean side
  channel (stage 4d), identical in every arm, counted, modelling the claims/CCD route by which measure calculators obtain this data. The
  generator does not emit PR1 or RXE. H1's exclusion component is tested only through the identity classes (missing DOB; duplicate merge or
  split), which break the patient link to side-channel resources; this restriction is prespecified.
- Reasoning (independent reviewer, accepted): writing Procedure.status "completed" asserts a fact the message does not carry; the IG delegates
  the value to the implementer, both examined converters write "unknown", and the project's normalization rule forbids fact inference. Option A
  rejected; option B rejected earlier; option C (second converter) no longer needed for this question but stays raised in the cut order for H5.
- Prespecified structural-loss result row, three entries: encounter-type code system (repaired by policy in arm A); procedure code and date
  (not carried by converter 1.0.19; carried by the second converter per template reading); procedure status (left to the implementer by the
  IG, "unknown" from both converters, "completed" required by the measure; no v2 route reaches the procedure exclusions through either).
- Gate 1 unchanged in form: full generator plus stage 4d; rerun on the whole population; every remaining difference named and on no defect-class path.
- Item 4.3 scope now: hospice and palliative encounters (travel as PV1), PID-10/22, IN1 where the trigger allows, CMS2 screening observations
  (OBX CWE), other vitals; stage 4d for Procedure, MedicationRequest, ServiceRequest, DeviceRequest and the assessment Observations the
  exclusions read. Side-channel resources are tagged by stage 4c like everything else.

## 2026-12-08 18:04 ET: option D chosen (author decision, "no doubt")
- Procedure-based exclusion data (procedures, medications, hospice and palliative records) will NOT be transported through the v2 route.
  They reach every arm through a declared clean side channel: the Synthea FHIR resources merged into each patient's bundle after conversion,
  identical in every arm, counted, prespecified, modelling the claims/CCD route by which real receivers obtain this data.
  Reasoning (independent review, 2026-12-08): writing Procedure.status "completed" would assert a fact the message does not carry; the IG
  delegates status to the implementer and both real converters examined decline to assert it; the study's rule is "repair representation,
  never infer a fact". Option A (stage 4b rule 3) rejected on that ground; option B rejected earlier.
- Consequences: H1's exclusion component is tested only through the identity classes (missing DOB, duplicate merge/split), which break the
  patient's link to side-channel resources; prespecified restriction. No PR1 or RXE defect can be priced; none was planned. The full generator
  (4.3) drops PR1 and RXE from scope and keeps hospice encounters, PID-10/22, PHQ screening observations and the CMS2 paths.
  Structural-loss result row, prespecified, now three entries: encounter-type code system (PV1-4), procedure code and date, procedure status.
  Gate 1 unchanged in form: the rerun must show the 123 closed through the side channel and every remaining difference named.
- To specify before build: which resource types the side channel carries (Procedure, MedicationRequest, ServiceRequest, DeviceRequest,
  the hospice/frailty/palliative Observations, Coverage for SDE), the rule that it is the same list in every arm, and how identity defects
  interact with it (side-channel resources are attached by the Synthea patient id; a merged or DOB-defective patient loses or gains them exactly
  as a real receiver's patient-matching would). Written into Proposal v1.9 and the condition-and-outcome registry.
- Gate 2 PASSED 2026-12-08 (evidence/gate2_reimpl_cms165_2026-12-08.md): scripts/reimpl_cms165.py reproduces the engine exactly, 22,481/22,481.
  Done ahead of schedule (was session 13) because it depended on nothing pending.
- Structure-name fix confirmed content-neutral on the whole population (full4 vs full2r identical, 22,481/22,481 both ways). Stage 4d side channel
  specified in PROTOCOL.md as a v1.9 draft for the author to accept.

## 2026-12-10 (session 7 part 2)
- Second measure: CMS2FHIR has no truth column on the pinned population (the measure reads a coded screening interpretation that Synthea never
  records; score-to-interpretation derivation is a fact inference and is not allowed). Pre-freeze measure change under consideration, on density
  counts only, before any defect result exists (not outcome-driven): CMS122FHIR (HbA1c > 9%, inverse polarity, 8,815 patients with results) as the
  second measure; CMS138FHIR (tobacco screening, cessation branch thin) as the conditional third, replacing CMS130 (procedure-based, poor fit under
  option D). Reviewer position and gates in evidence/second_measure_check_2026-12-10.md. Author decision pending the package read.
- Stage 4d built (scripts/side_channel.py; assemble_patient.py takes an index of Synthea sources; invert_normalization.py strips the 4d tag first).
  One-patient proof on 01e20fd0 (an ESRD-procedure patient): 617 side-channel resources, 280 dialysis/transplant Procedures with status completed
  from the source, round trip IPP 1 DEN 1 DENEX 1 NUM 0 = direct; inverse equals stage 0. Encounter references of pre-2026 side-channel resources
  are dropped and counted (the generator sends in-period encounters only). Gate 1 rerun launched on the whole population (label g1, arm A).
  Under option D the "rule-2-only" third arm is moot (no rule 3 exists); the two clean arms are A (rule 2 + side channel) and B (side channel only).
- Gate 1 first run: 123 -> 1 (evidence/gate1_run1_2026-12-10.md). The 1 named by the engine: a hospice admission starting 2025-12-17 and ending
  2026-01-01, which the generator's start-in-year filter omitted. Rule: the clean arm transports every encounter whose period overlaps the
  measurement year (generator conventions, PROTOCOL.md to be updated). Proven on the patient; gate 1 rerun (g2) launched with the expectation
  22,481/22,481 identical.
- Gate 1 PASSED 2026-12-10 (evidence/gate1_pass_2026-12-10.md): corrected generator + side channel reproduce the truth on 22,481/22,481 patients,
  0 differences, inverse PASS. Gates 1, 2, 3 passed; 4 partial; 5 open.

## 2026-12-10 (evening): second-measure package read; stage 4d join rule; gate 1 caveat
- CMS122FHIR v1.0.000 and CMS138FHIR v1.0.000 unpacked (pkgs/cms122, pkgs/cms138). Both QI-Core 6.0.0 with the same shared libraries as CMS165. No test cases shipped in either zip; CMS122 takes the re-implementation route (gate 2 analogue).
- Package discrepancy recorded: the MADiE export carries cqfm-improvementNotation "increase" for CMS122 (as for CMS138 and CMS165), while the eCQI specification page for CMS122v14 states "Lower score indicates better quality". Decision: the benchmark code never reads the package flag; CMS122 is declared inverse in the protocol from the eCQI page (author stamp pending in references/verified.md) and the inverse arithmetic is hand-checked on one worked example before freeze.
- Age band difference recorded for the predicted-direction table: CMS122 18 to 75, CMS165 18 to 85.
- Stage 4d join rule specified in PROTOCOL.md before the test (reviewer addition): the side channel joins only on the identity the v2 route delivered; no fallback to the source MRN. Four proof cases (clean, missing DOB, A40 merge, split) with expectations written. assemble_patient.py currently keys on the folder MRN and is changed before the proof runs (pre-freeze apparatus change, reason: this entry).
- Gate 1 caveat added: DENEX identity is partly by construction under option D; the v2 evidence is DEN and NUM; arm B and a rule-2-only arm stay as structural-loss rows.
- CMS138 third-measure threshold: proposed before the direct run, Denominator 2 >= 500 and Numerator 2 >= 100 on the direct population; author to confirm or amend before BLOCK 80.
- Reviewer notes accepted (2026-12-10, later): (1) inverse notation for CMS122 pinned from two sources, the eCQI page and the MIPS benchmark file's inverse-measure column, both to be stamped; package flag discrepancy to be filed on the ONC tracker, one Discussion sentence. (2) Identity defects named in the injector spec: wrongful merge (A40 joining two distinct patients, receiver applies A40) and unmerged duplicate (one patient, two MRNs, no A40); receiver linkage is identifier equality only, declared as the naive end of the linkage spectrum, no probabilistic matching; the four stage 4d proof cases cover both plus clean and missing DOB. (4) CMS138 threshold confirmed: Denominator 2 >= 500 and Numerator 2 >= 100 on the direct population.
- Converter fact verified at commit 4e104e5 (Observation.yml, DiagnosticReport.yml): Observation.category "laboratory" is written only when SPM-4 is present; otherwise no category; DiagnosticReport.category from OBR-24. Gate 1 bundles: every OBX Observation category-less, tagged qicore-simple-observation; the only vital-signs category is the rule 1 panel, whose category and profile come from the message's panel code 85354-9. Consequence: the clean arm's lab ORU carries SPM-4 so the converter writes the laboratory category itself; no receiver rule on that path. Candidate defect class logged, not admitted: ORU without SPM (category lost, HbA1c invisible to CMS122).
- Prediction before the CMS122 direct run: numerator route 1 (no result on most recent day) near zero in Synthea; routes 2 (> 9%) and 3 (no assessment) carry the numerator; the null-value class maps onto route 1 only.
- 2026-12-10 21:3x ET, direct runs (evidence/second_measure_direct_2026-12-10.md): CMS122 IPP 1433 DEN 1433 DENEX 34 NUM 343 rate 0.2452; routes 0 / 2 / 341. CMS138 Group 2 DEN 4, NUM 0: dropped by the pre-stated threshold. Scorer limitation logged (single-group TOTAL line).
- Prespecified from the route split, before any defect run: the > 9% promotion (down) mechanism on CMS122 is not evaluated (2 patients); CMS122 defect effects are predicted "up" (route 1 for null value, route 3 for lost message or lost category); the paired statement is that one null-value defect lowers CMS165 and raises CMS122, both worse in MIPS terms.
- 2026-12-10 21:40 ET, reviewer notes on the direct runs, accepted and logged before any defect run:
  (a) Framing: on this population CMS122 behaves as a test-completeness measure (341 of 343 numerator patients have no in-year assessment), not a value-threshold measure. The paper's pairing is "a value-threshold measure (CMS165) and a test-completeness measure (CMS122), one of them inverse"; "two polarities on one route" is withdrawn as the headline. The > 9% promotion mechanism stays not evaluated (2 patients).
  (b) Direction table entries for CMS122, written before the run: null value on the last reading -> route 1, up, near-linear in severity, exposure 1056 controlled patients (predicted cleanest up-sign in the paper); code-system swap -> near null (unrecognised reading, earlier reading promoted, still <= 9%).
  (c) SPM-absent ORU is a structural-loss row, not a severity-graded class: sender correct by its own conventions, receiver converter writes no laboratory category without SPM-4, exposure near 100%. Added as a third structural arm beside arm B (PV1-4 empty) and the rule-2-only arm; the severity grid is not widened. It cannot become a class after the freeze.
  (d) Scorer: the single-group TOTAL fault was caught before any reported number, by reading the raw MeasureReports per group; that is the purpose of the identical-path and raw-output controls. Per-group totals to be added to scripts/score_batches.py.
  (e) The 1% arm needs a decision in item 4.1, not a label: author decision pending (options: drop 1% and run 5/20/50; keep 1% as an exploratory floor outside H1; grow the population until 1% resolves). Measured facts for that decision: gate 3 at 1% gave -0.97, -0.75, -0.35 pp on three seeds, every bootstrap interval excluding zero; baseline bootstrap SE about 0.22 pp on CMS165's denominator; between-seed spread about 45% of the mean.
- 2026-12-10 21:41 ET, author decision, item 4.1 (severity ladder, one rule for every rung): H1 is tested at all three severities, 1%, 5% and 20%, on the sign criterion, per measure, per component (component delta with a patient-cluster bootstrap interval excluding zero in the predicted direction). The same criterion at every rung; no rung is labelled exploratory. Magnitude is descriptive at every rung: the three seed values, their mean, the patient-bootstrap interval and the seed spread; no magnitude hypothesis exists at any severity. Prediction written in advance: seed spread is largest at 1%, because which messages carry the defect dominates when few do (gate 3 observed about 45% of the mean at 1%). Ladder justification for Methods: 1% a rare fault, 5% a degraded sender, 20% a failing sender; rates set by the author, calibrated to no feed. Growing the population (about 4x) to stabilise magnitude at 1% is held as one Discussion sentence, not a design branch. Independent reviewer's 1 pp SE estimate withdrawn by the reviewer against the measured 0.22 pp.

## 2026-12-12 (session 9): join rule in code, proven; H1 exclusion component live
- scripts/assemble_patient.py rewritten to the stage 4d join rule (pre-freeze apparatus change, reason: PROTOCOL.md "Stage 4d join rule"). Regression jr1 on the gate 1 converter output: 2513/2513/245/1470, 22,481/22,481 identical in membership and in canonical form, inverse PASS.
- Four proof cases run (evidence/join_rule_proofs_2026-12-12.md): clean, missing DOB, wrongful merge, unmerged duplicate; all four match the expectations written on 2026-12-10. H1's exclusion component is declared live. Freeze-order item 1 closed.
- Source index cached at module level after the proofs (assembly time only).
- Direction-table entries from the join proofs (reviewer, 2026-12-12, written before any defect run): (a) unmerged duplicate (split) on a non-excluded patient is a numerator-loss mechanism: the BP or lab panels follow the fragment that carries no diagnosis, so the scored patient loses its most recent reading; CMS165 down, CMS122 route 3 up. (b) wrongful merge removes the absorbed patient from scoring and may import an exclusion to the survivor; predicted "mixed, denominator-reducing", no direction.
- Retention rule for raw scoring output (set 2026-12-12, before any study run): raw MeasureReports are kept for the confirmatory runs (holdout seeds and holdout population) and discarded for every other run once the population summary (results/score_<label>.json), per_patient.json and a SHA-256 of the raw set (results/raw/score_<label>/raw.sha256) are written. Superseded pre-freeze runs (full to full4, full2r, g1, the power-cut g2 assembly, the nine dry runs) had their raw reports and bundles removed on 2026-12-12 under disk pressure; their summaries and per-patient files remain, and every number cited from them is in evidence/ or results/.
- 2026-12-13 00:50 ET: CMS122 structural loss through v2 explained by engine test, not reasoning (evidence/cms122_v2_structural_loss_2026-12-13.md): problem-list route dead (measure reads encounter diagnoses only), DG1 route dead (converter writes no clinicalStatus; prevalenceInterval never overlaps); both-category representation with the delivered status restores IPP. First engine check (2026-12-12) was invalid (missed a retinopathy Condition in the Diabetes value set) and is superseded. Option A withdrawn on the bright line; decision between B (receiver rule 3, structural row kept) and C (CMS122 structural-only) pending the reviewer.
- 2026-12-13: CMS122 dry null grid passed (freeze-order item 3 for CMS122): nine runs, numerator-only gains via route 1, all intervals exclude zero, means +0.67 / +3.79 / +15.27 pp.
- 2026-12-13 10:20 ET, author decision after independent review: option B. Stage 4b rule 3 (receiver convention, narrow form: add encounter-diagnosis as a second category only when Condition.encounter was set from the delivering PV1 and clinicalStatus came from PRB-14; nothing else touched; invertible; counted) written into PROTOCOL.md; the generator now carries the PV1 of the encounter the source records for each problem inside the PPR (clean-arm transport of a source fact, the rule's precondition). Pre-freeze apparatus change; trigger IPP 0 of 1433 on cm2. CMS122 native-representation result stays as the structural row. Finding recorded for the paper: CMS165 reads problem-list and encounter-diagnosis Conditions (CQL lines 42 to 44), CMS122 encounter-diagnosis only (line 55); same QI-Core edition, same converter, different answers for the same patient.
- 2026-12-13: item 4.1 justification noted: 1% intervals exclude zero on both measures.
- 2026-12-13 10:17 ET: CMS122 re-implementation PASSED (evidence/gate2_reimpl_cms122_2026-12-13.md): 1433/1433/34/343, routes 0/2/341, 22,481/22,481 identical to the engine. Freeze-order item 4 closed for both measures.
- 2026-12-13 12:12 ET: CMS122 gate 1 PASSED under rule 3 (evidence/gate1_cms122_pass_2026-12-13.md): 1433/1433/34/343, routes 0/2/341, 22,481/22,481 identical; CMS165 unchanged 2513/2513/245/1470, 22,481/22,481. Freeze-order items 1 to 4 closed for both measures; freeze table sent to the independent reviewer.
- 2026-12-13 17:40 ET: structural arms run with the current generator (evidence/structural_arms_2026-12-13.md): arm B IPP 0 on both measures; rule-2-only DENEX 124 (121 exclusions not carried); SPM-absent CMS122 NUM 1399 rate 1.0 (routes 0/0/1399), CMS165 unchanged. All matched the predictions in protocol/direction-table.md. Gate 5 structural rows closed.
- 2026-12-13: registry Block B (protocol/direction-table.md) and the sealed seeds (protocol/seeds.md) drafted before any defect run; holdout injection seeds 11 and 12 and holdout population seed 20261220 proposed, author to confirm at the tag. Noted: the direction table predicts no class that moves the CMS165 rate up or the CMS122 rate down; H1 is therefore a component-level statement (as restated by the reviewer 2026-12-10) and v1.9 must word it so.
- 2026-12-13 17:45 ET: H1 wording fixed for v1.9 (reviewer): component delta defined (signed change in a population count with its own bootstrap interval); predicted-positive and predicted-negative cell sets per measure written in protocol/direction-table.md; pass clause = at least one of each with intervals excluding zero on all three seeds and no predicted cell reversed; "no basis" cells reported, not counted. Reviewer: structural arms are results; SPM-absent row goes in the abstract beside arm B; rule-2-only row answers "what the side channel buys".
- 2026-12-13 17:50 ET, revised freeze order (self-audit, accepted by the independent reviewer): the tag follows the injector and the delta machinery, not precedes them; acceptance checklist items 2 (no-change injection) and 9 (delta machinery) must pass before the tag. Order: converter probes (OBX-3 LOINC-name variants; alternate receiver zone over the population) -> injector -> validator and delta code -> controls 2 and 9 -> run plan with measured timings -> Methods conventions, Block A, OSF text, v1.9, stamps, literature pass, fresh-clone dry run -> tag.
- Run plan conditions written before any grid run: (a) subset reconversion is the closure of every identity group any defective message touches, and one prespecified check per class (subset reconversion equals full reconversion, patient-identical) joins the acceptance list before the first grid run; (b) the IPP-subset shortcut applies only to classes whose injection points are OBX fields (null value, code-system swap); timezone shift touches PV1-44 and runs on the full population; classes qualify by the segment they touch, not by name; (c) parallel assembly is engineering, confirmed once by byte-identical output against the single-process run and logged. Measured full round trip 2026-12-13: convert 1414 s, assemble 2769 s, score 699 + 551 s; the 150-run budget is rebuilt from these.
- The second converter arm stays "cut candidate, feasibility unverified" in writing until a probe says otherwise.
- 2026-12-13 17:55 ET, open decision before the tag (from the stamp check): the CY2027 QPP final rule applies flat benchmarks retroactively to Quality ID 001 for CY2026 under the Medicare CQM collection type (MSSP ACOs); H3's ACO tier for CMS122 must either price 001 on the flat benchmark (a third, structurally different column) or stay MIPS-only for that measure. Author decides before the tag; the final rule text itself is opened and stamped, the fact sheet is secondary. Also fixed from the stamps: H4's middle profile level is US Core STU 6.1.0 (the version QI-Core 6.0.0 depends on).
- 2026-12-13 18:00 ET: QPP 2026 benchmark file "2026 MIPS Quality Benchmarks_20261213.csv" downloaded by the author (pkgs/benchmarks/, git-ignored; SHA-256 recorded in verified.md). Column G "Inverse": Quality ID 001 = Yes, 236 = No, on all three collection types (MIPS CQM, Medicare Part B Claims, eCQM); CMS eCQM ID column carries CMS122v14 and CMS165v14 on the eCQM rows; benchmark type Historical. Average performance rates on the eCQM rows: 001 40.91, 236 66.06; the study population's direct rates are 24.5 (CMS122) and 64.8 (CMS165): CMS122's synthetic diabetics are better controlled than the national reporting population (Limitations).
- 2026-12-13 18:20 ET, from the stamps: the HL7 V2-to-FHIR IG v1.0.0 (package hl7.fhir.uv.v2mappings#1.0.0, generated 2025-10-07) contains DG1-to-Condition, DG1-to-Encounter, DG1-to-EpisodeOfCare and PR1-to-Procedure maps and NO PRB map; the PRB-to-Condition mapping (clinicalStatus PRB-14, verificationStatus PRB-13, category 'problem' if from PRB-3, 'diagnosis' if from DG1, encounter PV1-19) is the FHIR R4 4.0.1 Condition resource's own v2 mapping, section 9.2.7.3. Rule 3's attribution corrected in PROTOCOL.md and the coverage matrix: the convention departs from the base specification's category default, and the IG is cited only for DG1 and PR1. PR1 map rows read verbatim: status 'to be determined by the implementer. If not clear, use "unknown"'; PR1-3 to Procedure.code; PR1-5 to performedDateTime.
- 2026-12-13 18:10 ET, converter probes session 10 (evidence/converter_probes_session10_2026-12-13.txt), all eleven predictions matched: OBX-3/OBR-4 name LN and v3-loinc -> http://loinc.org; LOINC, LNC, 99LOINC -> urn:id:<name>; PRB-3 SCT -> http://snomed.info/sct, SNM -> http://terminology.hl7.org/CodeSystem/snm, SNOMED -> urn:id:SNOMED; PV1-4 system dropped under SCT, SNM and SNOMED alike. Two-zone conversion: wall clock kept, offset follows the receiver zone (-05:00/-08:00; -04:00/-07:00 in daylight time). Population arithmetic (2,500-patient sample): about 15% of in-year BP panels, 20% of HbA1c results, 14% of encounter starts at 16:00 to 18:59 wall clock cross a UTC day under a zone three hours west. Direction-table cells for code-system swap and timezone shift now rest on P10; timezone stays near null with the mechanism stated. Stage 3b closed; injector spec may proceed.
