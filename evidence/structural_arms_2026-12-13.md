# Structural-loss arms with the current generator, converter and assembly (registry rows; run 2026-12-13, scripts/run_structural_arms.sh)

Generator as at commit 39484fa (HbA1c ORU with SPM-4, PV1 in each PPR), converter 1.0.19, stage 0 join rule, rules 1 to 3, stage 4c, side channel
(except the rule-2-only arm). 513,875 messages in every arm, 0 conversion failures. Expectations written before the run (protocol/direction-table.md,
structural rows). Engine fqm-execution 1.8.6; pinned manifest.

| arm | what differs from the clean arm | CMS165 | CMS122 | patient-level classes | expected |
|---|---|---|---|---|---|
| Arm B (label sB): PV1-4 without a code system | generator --arm B; rule 2 finds nothing to repair (enc_type_repaired 0) | IPP 0 DEN 0 DENEX 0 NUM 0 | IPP 0 DEN 0 DENEX 0 NUM 0 | CMS165: 2513 IPP lost, 19,968 identical; CMS122: 1433 IPP lost, 21,048 identical | both IPP 0: matched |
| Rule-2-only (label r2only): no side channel | assembled from the cm3 converter output without stage 4d | IPP 2513 DEN 2513 DENEX 124 NUM 1555, rate 0.6509 | not defined | 22,360 identical; 121 "exclusion not carried" (85 controlled -> numerator, 36 uncontrolled) | DENEX about 124: matched (2026-12-10 value reproduced) |
| SPM-absent (label sSPM): lab ORU without SPM | GENFLAGS=--no-spm; converter writes no laboratory category | IPP 2513 DEN 2513 DENEX 245 NUM 1470, 22,481 identical | IPP 1433 DEN 1433 DENEX 34 NUM 1399, rate 1.0; routes 0 / 0 / 1399; 21,425 identical, 1056 numerator differs | CMS165 unchanged; CMS122 NUM 1399 routes 0/0/1399: matched |
| Native chronic-diagnosis representation (run cm2, 2026-12-12): no rule 3 | PPR -> problem-list only; DG1 -> no status | unchanged | IPP 0 of 1433 | 1433 IPP lost | measured before prediction; the trigger for rule 3 |

All four rows are prespecified structural losses, reported with one value each and never severity-graded. Inverse checks PASS in sB, r2only, sSPM.
Timing: arm B 523 + 396 s scoring; r2only 483 s; sSPM 638 + 506 s; whole queue 3 h 45 min.
