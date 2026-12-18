# Predicted-direction table (registry Block B; written before any defect run; part of the tagged tree)

Drafted 2026-12-13 after the apparatus gates and before the injector exists. Every prediction names the apparatus fact it rests on; a cell with
no such fact says "no basis" rather than guessing. Components: IPP, DEN (= IPP for both measures), DENEX, NUM, and the reported rate
NUM / (DEN - DENEX). Signs are the direction of the RATE. For CMS165 (controlling high BP, higher is better) "down" means the practice looks
worse; for CMS122 (poor control or no test, inverse, lower is better) "up" means worse. Stratum rule for CMS122: the direction table is
stated for the whole denominator; the one-reading stratum (patients with a single in-year HbA1c) is reported beside it, because on that stratum
a lost or nulled result cannot be replaced by an earlier reading and the up movement is maximal; in the many-reading stratum a nulled last-day
reading moves the patient to route 1 (still up), so the sign is the same and only the magnitude differs. The > 9% promotion mechanism (route 2
flips) is not evaluated: 2 patients (decisions-log 2026-12-10).

Severity is the fraction of messages carrying the defect. Injection points are the ones in the proposal's class table (v1.8 section 5).
Apparatus facts cited: G3 = gate 3 dry grid (CMS165); A1C = CMS122 dry grid 2026-12-13; JP = join proofs 2026-12-12; P7 = converter probes
session 7; P10 = converter probes session 10 (2026-12-13: coding-system name variants and the two-zone conversion, evidence/converter_probes_session10_2026-12-13.txt);
UTC = measurement period evaluated in UTC (2026-12-08); CL = cm3 clean round trip (both measures identical to direct).

## CMS165FHIR v1.0.000

| class (injection point) | IPP | DENEX | NUM | rate | basis |
|---|---|---|---|---|---|
| Null or truncated value (OBX-5 on a BP component) | 0 | 0 | down, near-linear in severity, about 0.66 to 0.69 pp per point | DOWN | G3: nine runs, numerator-only losses; the clean round trip reproduces the direct truth (CL) |
| Code-system swap (OBX-3 coding system name on the BP OBX) | 0 | 0 | down: an unrecognised system makes the reading unusable to the panel rule and the measure; the most recent usable reading moves earlier | DOWN; smaller than null at equal severity only if an earlier same-day or later reading survives | P10: LN and v3-loinc map to http://loinc.org; LOINC, LNC, 99LOINC become urn:id names outside every value set, so the reading is invisible to the panel rule and the measure; P7 for CPTM/v3-rxNorm vs C4/RXNORM; magnitude: at most the null effect at equal severity (the reading is lost rather than nulled; an earlier same-day reading can substitute) |
| Timezone shift (OBX-14, PV1-44; sub-condition b, offset absent with a wrong receiver zone) | 0 except at the year boundary | 0 except at the year boundary | near null: a reading or encounter moved by hours changes the result only when it crosses a day or the period boundary | NEAR NULL, pre-declared; any effect at the boundaries, direction mixed | P10: the converter keeps the wall clock and changes the offset with the zone (-05:00 to -08:00; -04:00 to -07:00 in daylight time); population arithmetic (2,500-patient sample): about 15% of in-year BP panels, 20% of HbA1c results and 14% of encounter starts fall at 16:00 to 18:59 wall clock and move to the next UTC day under a zone three hours west; effect reaches the measure only through same-day grouping and the December 31 boundary; sign not predicted, expected near null |
| Missing date of birth (PID-7 blank) | down (patient fails the age test) | 0 on the exclusion path (JP case 2: side channel attaches) | down in count, proportional | mixed, denominator-reducing: removed patients are a random draw, so the rate moves only by sampling; no systematic direction | JP case 2; CL |
| Wrongful merge (A40 joining two distinct patients, receiver applies it) | down by one per merge (absorbed patient leaves) | may rise: the survivor imports the absorbed patient's exclusion data (JP case 3) | mixed: the survivor's most recent reading may now be the absorbed patient's | MIXED, denominator-reducing | JP case 3; reviewer prediction 2026-12-12 |
| Unmerged duplicate (one patient under two MRNs, no A40) | 0 or up (the fragment can gain IPP only if it carries a diagnosis and a qualifying encounter; in JP case 4 it did not) | down for the fragment that carries the panels but no exclusion data | down: panels follow the fragment without the diagnosis, the scored patient loses its most recent reading (JP case 4) | DOWN | JP case 4; reviewer prediction 2026-12-12 |

## CMS122FHIR v1.0.000 (inverse)

| class (injection point) | IPP | DENEX | NUM | rate | basis |
|---|---|---|---|---|---|
| Null or truncated value (OBX-5 on the HbA1c OBX) | 0 | 0 | up via route 1 (no result on the most recent day), near-linear, about 0.75 pp per point; exposure 1,056 controlled patients | UP (worse) | A1C: nine runs, route-1 gains only; CL |
| Code-system swap (OBX-3 on the HbA1c OBX) | 0 | 0 | near null: an unrecognised reading is not a lab observation at all; an earlier reading is promoted and stays <= 9% in all but 2 patients; the only up path is a patient whose single in-year reading is hit (route 3) | NEAR NULL overall; UP on the one-reading stratum | reviewer prediction 2026-12-10; route counts 0/2/341; stratum rule above; P10 for the name variants |
| Timezone shift (OBX-14) | 0 | 0 | near null except at the year boundary (a reading moved out of or into the year changes route 3) | NEAR NULL, pre-declared | P10 and the arithmetic above (HbA1c: 20% of in-year results at 16:00 to 18:59); near null; sign not predicted |
| Missing date of birth (PID-7 blank) | down | 0 on the exclusion path | down in count | mixed, denominator-reducing | JP case 2; note the 18 to 75 band (not 18 to 85) |
| Wrongful merge | down by one per merge | may rise | mixed | MIXED, denominator-reducing | JP case 3 |
| Unmerged duplicate | 0 or up | down for the fragment with the results | up: the HbA1c results follow the fragment without the diagnosis; the scored patient enters route 3 | UP | JP case 4 by analogy (BP there; HbA1c travels the same ORU route, CL) |

## Structural rows (not graded; one value each, prespecified)
| row | CMS165 | CMS122 | status |
|---|---|---|---|
| Arm B, PV1-4 without code system | IPP 0 of 2513 | IPP 0 of 1433 (predicted) | CMS165 measured 2026-12-08; both rerun 2026-12-13 (queue) |
| Rule-2-only (no side channel) | IPP 2513, DENEX about 124 | not defined for CMS122 | measured 2026-12-10; rerun 2026-12-13 |
| SPM-absent lab ORU | unchanged | IPP 1433, NUM 1399, rate 1.0, routes 0/0/1399 (predicted) | run 2026-12-13 (queue) |
| Native representation of a chronic diagnosis (no rule 3) | unchanged | IPP 0 of 1433 | measured 2026-12-12 (cm2) |

## H1 as it will be read against this table (wording for v1.9; reviewer tightenings 2026-12-13)

Definition. A component delta is the change in the count of a population (NUM, DEN, DENEX) between the defective arm and the clean arm, signed,
with its own patient-cluster bootstrap interval. H1 reads component deltas, not the rate. The rate columns above are descriptive.

Predicted cells by sign (the test set):
| measure | predicted positive cells | predicted negative cells |
|---|---|---|
| CMS165 | DENEX: wrongful merge (survivors importing exclusion data from outside the IPP) | NUM: null value, code-system swap, unmerged duplicate; DEN: missing DOB, wrongful merge, unmerged duplicate; DENEX and NUM: missing DOB (rate-neutral loss) |
| CMS122 | NUM: null value (route 1), code-system swap (route 3, small), unmerged duplicate (route 3) | DEN: missing DOB, wrongful merge, unmerged duplicate; NUM: wrongful merge; DENEX and NUM: missing DOB (rate-neutral loss) |
Refinement 2026-12-15 (before the tag, after the apparatus gate rows on seed 1; registry Block A carries the same cells with the run each rests
on): unmerged duplicate predicts IPP and DEN down on both measures (the original fragment loses its in-period qualifying encounter, the new
fragment has no diagnosis; gate rows SPL-20-165-s1 -273, SPL-20-122-s1 -100), replacing "DEN 0 or up"; wrongful merge is stated per pair type
(DEN down only for merges with both partners in the IPP; DENEX up only for survivors importing exclusion data from outside the IPP) and CMS122
NUM down (gate row MRG-20-122-s1 -36) replacing "mixed"; missing DOB predicts IPP, DEN, DENEX and NUM all down by about the severity with the
rate about unchanged; code-system swap on CMS122 predicts NUM up, small, via route 3 (was "near null"), and on CMS165 NUM down at about the
null-value magnitude; the negative control is a predicted zero on every component, not "no basis". "Near null" cells are report-only under the
pass clause.
So CMS122 has predicted negative cells (DEN under both identity defects) even though no class is predicted to move its rate down; "none predicted"
in the rate column is a statement about the rate only, which H1 no longer reads.

Pass clause. H1 passes, per measure and at every severity (item 4.1), if at least one predicted-positive cell and at least one predicted-negative
cell have bootstrap intervals excluding zero in the predicted direction on all three seeds, and no predicted cell shows the opposite sign with an
interval excluding zero. A "no basis" cell that moves is reported, not counted, for or against. The direction table is therefore the test; it is
in the tagged tree and is not edited after the tag.

## Additions 2026-12-14 (before the tag; no cell prediction changed)
- Timezone mechanism (both sub-forms): the converter honours an explicit offset (evidence/splice_gates_2026-12-14.md, TZa probe) and applies the
  receiver zone to offset-less timestamps, so a shifted message changes a count only when the shift carries an event across the measurement-period
  boundary or reorders a patient's most recent reading; at 20% severity, seed 1, both forms gave counts identical to the clean arm on both measures.
  The near-null prediction stands; TZb stays in the core grid as the realistic negative control.
- MRG and SPL cells: the predicted signs rest on the join-rule proofs (2026-12-12) and were first seen on real runs in the splice-gate rows
  (apparatus, seed 1 at 20%): MRG DENEX up on both measures, CMS122 NUM down; SPL IPP and DEN down on both measures. Those rows are evidence that
  the machinery moves the predicted cells, not results.

## Structural rows on the second converter arm c2+ (H5, prespecified 2026-12-15; run as clean streams on c2+ before any c2+ defect row)
Naming: "c2" names the second converter and its probes; the arm's rows and tables are "c2+" (PROTOCOL.md, second converter arm).
On 2026-12-15 the three rows were left unpredicted. Predictions were written on 2026-12-17 from the c2 behaviour probes
(evidence/c2_behaviour_probes_2026-12-17.md), in the header of scripts/run_structural_arms_c2.sh, before the run; results
evidence/structural_arms_c2_2026-12-17.md.
| row | c1 result (2026-12-13; native: cm2, 2026-12-12) | c2+ prediction (2026-12-17) | c2+ result (2026-12-17) | reading |
|---|---|---|---|---|
| arm B-c2 (realistic PV1-4, no receiver code system) | IPP 0 on both measures | IPP 0 on both measures | IPP 0 on both; same 2,513 and 1,433 patients lost | layer, not converter |
| native chronic-diagnosis-c2 (no rule 3) | CMS122 IPP 0; CMS165 unchanged | CMS122 IPP 0; CMS165 unchanged | CMS122 IPP 0 (1,433 lost); CMS165 identical | layer, not converter |
| SPM-absent-c2 | CMS165 unchanged; CMS122 rate 1.0, routes 0/0/1399 | the same | the same, 1,056 numerator patients, routes 0/0/1399 | layer, not converter |
| c2-shipped (shipped templates only, no PPR_PC1 template) | not applicable | observed before prediction (2026-12-16) | IPP 0 on both; 4,319 of 22,481 patients with no record; 385,700 PPR messages untemplated | the shipped converter delivers no problem list |
| MRG-c2+ (the three MRG streams at 20%) | the first converter's MRG rows of the core grid (not yet run) | every patient identical to the c2+ clean arm (decisions-log 2026-12-17 12:35) | runs with the 18 c2+ streams | the merge reaches the receiver only through the first converter |

## Direction table for arm c2+ (H5; the six classes at 20%; written 2026-12-17 before any c2+ defect row, from the c2 probes)
Rule (PROTOCOL.md, second converter arm): the same predicted cells as the first converter's rows at 20% (registry tiers core, 20%) unless a
probe gives a reason to differ, with the reason named. No probe gives one, except for wrongful merge.
| class | c2+ prediction, both measures | basis on the second converter (probe) |
|---|---|---|
| null value (OBX-5) | as the first converter: CMS165 NUM down, prior reading promoted; CMS122 NUM up via route 1; DEN 0, DENEX 0 | NV probe (evidence/c2_nv_dob_probe_2026-12-17.txt): the second converter keeps the Observation and writes no value element (the first writes a unit-only valueQuantity). CMS122: an HbA1c assessment without a result, route 1, as the first. CMS165: receiver rule 1 pairs only readings with a valueQuantity, so no panel is formed and the reading is absent; under the first converter the value-less reading is not read as a reading either (pilot, apparatus seed 99, evidence/pilot_run_2026-12-13.md); in both the prior reading is promoted. Receiver diagnostic bp_unpaired rises under c2+ (a count, not a population) |
| code-system swap (OBX-3.3, OBR-4.3) | as the first converter | session-10 probes (evidence/c2_behaviour_probes_2026-12-17.md): the unknown name LNC becomes urn:id:LNC (first) and http://example.com/v2-to-fhir-converter/CodeSystem/LNC (second); neither is LOINC, so the reading is lost in both; no R step touches Observation.code |
| receiver time zone (graded) | as the first converter: near null except at the year boundary | two-zone probe (evidence/c2_zone_probe_2026-12-17.txt): both converters write the run zone's offset on offset-less times; exception the repeated fall-back hour (methods-conventions section 10) |
| missing date of birth (PID-7) | as the first converter | NV and DOB probe: Patient.birthDate absent in both |
| unmerged duplicate (PID-3) | as the first converter | behaviour probes: both converters write PID-3 as the Patient identifier; the receiver's join rule is the same in both arms |
| wrongful merge (ADT A40) | structural: every patient identical to the c2+ clean arm | A40 probe (evidence/a40_probe_2026-12-17.txt): the merge arrives as a Linkage, which the receiver does not join on (decisions-log 2026-12-17 12:35) |

