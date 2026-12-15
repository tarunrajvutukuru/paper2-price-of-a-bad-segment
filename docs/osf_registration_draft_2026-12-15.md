# OSF preregistration text (draft 2026-12-15, generic preregistration template; the author edits every section into his words before registering; every statement traces to the repository file named in brackets)

## Title
The Price of a Bad Segment: what one realistic HL7 v2 defect costs in MIPS quality points under two pinned open-source v2-to-FHIR converters and two electronic clinical quality measures

## Authors
Tarun Raj Vutukuru, MS, PharmD; Independent Researcher, Fairfax, VA.

## Description
Health systems and accountable care organizations compute electronic clinical quality measures (eCQMs) from HL7 v2 message feeds converted
to FHIR. This study measures what single, realistic message-level defects do to two eCQMs (CMS165, controlling high blood pressure, and
CMS122, diabetes glycemic status assessment, an inverse measure) after conversion by a pinned open-source converter and assembly by a
declared receiver, and what those changes are worth under the MIPS benchmark tables. All data are synthetic (Synthea); no human-subjects
data are used. [PROTOCOL.md; protocol/methods-conventions-prose.md]

## Hypotheses
H1 (primary, confirmatory). Message-level defects move the measures' population components in predicted directions. Tested per measure
and per severity (1%, 5%, 20%) at the component level (numerator, denominator, denominator exclusion): the test passes if at least one
predicted-positive cell and at least one predicted-negative cell show component deltas whose patient-cluster bootstrap intervals exclude
zero in the predicted direction on all three core seeds, with no predicted cell reversed. The predicted cells per class and measure are
fixed in the direction table and the registry. [protocol/direction-table.md; protocol/registry-block-a.md]
H2 (descriptive). Dose-response: component deltas across the three severities, reported per class; fan-out (FHIR resources touched per
injected defect) reported beside each effect. No inferential claim.
H3 (descriptive pricing). The same rate change prices to different points and dollars across three benchmark tables: historical eCQM,
flat MIPS CQM, and the ACO column under the Medicare CQM collection type, which the CY 2027 PFS final rule (91 FR 70992, FR Doc.
2026-22743, section IV, "Scoring the Quality Performance Category for Shared Savings Program ACOs"; codified text at 42 CFR
414.1380(b)(1)(ii)(F)(2) as read in the rule) scores with flat benchmarks from performance year 2026 for Quality IDs including 001 and 236
(and 134, not studied). Three output tiers, kept apart in every table: observed (population counts and rates), modelled MIPS (decile and
points under each table), illustrative dollars (two framings: the statutory payment adjustment and the historically realized adjustment from the QPP
Experience public use files; three practice sizes, the PUF's practice-size strata, stamped before the tag). Dollars never carry a claim
and are never "actual lost revenue"; performance year 2026 pays in 2028. [evidence/inverse_flag_hand_check_2026-12-14.md;
protocol/references/verified.md]
H4 (secondary). Detectability: for each class at 20% severity, a fixed random sample of 300 defective bundles (seed 2, stratified by measure
for the OBX-field classes) with their clean counterparts is validated at three profile levels made by construction (base FHIR R4 4.0.1; US
Core 6.1.0; QI-Core 6.0.0). A defect is caught at a level when the defective bundle carries at least one validator error its clean
counterpart does not. Reported per class: share caught at each level, first level caught, and the cross-tabulation against "moves the score
by one decile or more" on the historical eCQM table. Controls: two positive, one negative. Beside H4, one result row reports the validator
errors every clean bundle carries, split by origin (converter conventions, receiver forms, validator behaviour): the clean round trip is not
valid FHIR by the official validator yet scores identically to the source. [PROTOCOL.md, H4 validation design;
evidence/validator_origin_attribution_2026-12-15.md]
H5 (secondary). The defect price list depends on the converter: on a second converter (microsoft/FHIR-Converter, pinned), the six classes at
20% on the three core seeds; a class whose component-delta sign or historical-table decile differs between the arms on all three seeds is
converter-dependent; the count per measure is the result, with a paired-bootstrap magnitude ratio. The three structural rows are run on
the second arm first; the difference between the receiver conventions each converter needs is itself reported. [PROTOCOL.md, second
converter arm]
H6 (exploratory). Co-occurrence: code-system swap and wrongful merge at 20% on one stream; component deltas are expected to equal the sum of
the single-class cells to within the overlap for unmerged patients, with departures confined to merged pairs reported as interaction.
[protocol/injector-spec.md section 5]

## Design
Synthetic population: Synthea, pinned build, population seed 20261207, 22,481 records. Clean stream: 513,875 HL7 v2 messages (ADT, ORU,
PPR) generated by the study's own generator from the source records under stated conventions. Converter: LinuxForHealth
hl7v2-fhir-converter 1.0.19 (commit 4e104e5). Receiver: identity join rule, visit and Organization collapse, three normalization rules,
profile tags, a declared side channel for exclusion-bearing resources; all deterministic, counted, invertible, identical across arms.
Engine: fqm-execution 1.8.6, measure packages CMS165FHIR v1.0.000 and CMS122FHIR v1.0.000, value sets under the pinned manifest. The clean
arm reproduces the direct scoring of the source records exactly (22,481 of 22,481 patients identical on both measures). [PROTOCOL.md;
evidence/cm5_clean_arm_2026-12-15.md]
Defect classes: null value (OBX-5), code-system swap (OBX-3.3, OBR-4.3), receiver time zone (graded), missing date of birth (PID-7),
wrongful merge (ADT A40), unmerged duplicate (PID-3 after a cut date); secondary: wrong explicit offset; negative control: name placeholder.
Severity = share of eligible units, per message for the OBX-field and timezone classes and per patient for the identity classes;
eligible = carrying the field and in the measurement year; manifests with byte-identical inversion. [protocol/injector-spec.md]
Run rows: 108 core rows (6 classes x 3 severities x 2 measures x seeds 2, 3, 4), 2 secondary, 2 control, 2 exploratory, 36 second-converter
rows; holdout: seeds 11 and 12 on a second population (seed 20261220), untouched until the core grid is reported. [protocol/registry-block-a.md;
protocol/seeds.md; protocol/run-plan.md]

## Sampling plan
Core population already generated (2026-12-07); holdout population generated only after the core grid is reported. Injection seeds 2, 3, 4
(core), 11, 12 (holdout); 1 and 99 are apparatus seeds. [protocol/seeds.md]

## Variables
Per run row and measure: initial population, denominator, denominator exclusions, numerator; component deltas against the clean arm with 95%
patient-cluster bootstrap intervals (seed 20261208, B = 2000); rate change in percentage points; exposure (units eligible, injected, patients
changed); CMS122 numerator route split; decile placement on each benchmark table; validator detectability (H4).

## Analysis plan
As in H1 to H6 above. Structural rows (prespecified, already observed on the first converter and listed below): arm B (realistic PV1-4
without a receiver code system), rule-2-only (no side channel), SPM-absent laboratory messages, native chronic diagnosis (no rule 3);
each one value per measure, reported beside the graded classes and repeated on the second converter. Bootstrap: patient-cluster
percentile intervals (B = 2000, seed 20261208), union of patient ids across arms, absent = zeros; a cluster is the delivered identifier with
the split suffix removed, and the two partners of a wrongful merge, read from the injection manifest, form one cluster. The clustering is
analysis after scoring; it reads no source record and touches no bundle (the receiver never consults the source for identity).
Multiple comparisons: H1 is the confirmatory result; H4 and H5 are prespecified secondaries with their own criteria; H2, H3 and H6 carry no
inferential claim. [PROTOCOL.md item 4.1; scripts/bootstrap_components.py]

## What was observed before registration
Listed in full in PROTOCOL.md ("Observed before the tag"): dry grids on direct FHIR (apparatus calibration), the four structural arms, a
pilot on apparatus seed 99, the subset-equals-full check and the splice gates on apparatus seed 1 at 20% (six classes scored), checklist
item 9, the H4 controls on five clean bundles, the co-occurrence stream on a 30-patient apparatus sample, and, if run before the tag, the
second converter's behaviour probes and structural rows. Anything run between this text and the tag is appended to that section before
the tag. No core seed was run; no holdout seed or population was generated or previewed. Predicted cells were refined before registration
after the apparatus rows, with the refinement dated and reasoned in the registry.

## Data and code
Repository tarunrajvutukuru/paper2-price-of-a-bad-segment at the freeze tag named in this registration; Zenodo DOI of the release; the
generator, injector, receiver, scoring and analysis scripts; protocol, direction table, registry, seeds, run plan, evidence files. Large
generated trees are regenerable from the pinned tools and seeds.
