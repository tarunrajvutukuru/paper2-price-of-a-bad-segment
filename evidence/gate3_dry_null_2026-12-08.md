# Gate 3: expected effect of the null-value defect by dry injection on Synthea-direct FHIR (2026-12-08)

Method: scripts/dry_inject_null.py removes valueQuantity from both components of a seeded random fraction of 85354-9 panels in the
Synthea-direct tagged bundles (one ORU carries one panel, so panel fraction = message fraction); scripts/score_batches.py scores;
scripts/compare_arms.py classifies every patient; scripts/bootstrap_delta.py gives a patient-cluster bootstrap interval (B=2000, seed 20261208).
No v2 message, generator or converter is involved. Seed 1 at 5% ran on all 22,481 patients and showed IPP, DEN and DENEX unchanged with
19,968 non-IPP patients identical (results/compare_direct_cms165_all_vs_dry_null_s05_seed1.md); the other eight runs are on the 2,513 IPP
patients only (results/raw/direct_ipp_ids.txt), which is exact for a value defect. Reference: direct IPP 2513 DEN 2513 DENEX 245 NUM 1470, rate 0.6481.

| severity | seed | panels nulled | patients touched | last BP day nulled | numerator flips (all losses) | rate | delta pp | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1% | 1 | 209 | 199 | 28 | 22 | 0.6384 | -0.97 | [-1.41, -0.57] |
| 1% | 2 | 209 | 189 | 27 | 17 | 0.6407 | -0.75 | [-1.14, -0.44] |
| 1% | 3 | 209 | 185 | 22 | 8 | 0.6446 | -0.35 | [-0.62, -0.13] |
| 5% | 1 (whole population) | 5467 | 4088 | 784 | 65 | 0.6195 | -2.87 | [-3.56, -2.22] |
| 5% | 2 | 1047 | 725 | 136 | 83 | 0.6116 | -3.66 | [-4.46, -2.88] |
| 5% | 3 | 1047 | 729 | 140 | 79 | 0.6133 | -3.48 | [-4.30, -2.76] |
| 20% | 1 | 4188 | 1671 | 508 | 325 | 0.5049 | -14.33 | [-15.77, -12.94] |
| 20% | 2 | 4188 | 1710 | 485 | 274 | 0.5273 | -12.08 | [-13.46, -10.78] |
| 20% | 3 | 4188 | 1701 | 498 | 297 | 0.5172 | -13.10 | [-14.55, -11.73] |

Means: 1% -0.69 pp; 5% -3.34 pp; 20% -13.17 pp. Slope 0.66 to 0.69 pp per percentage point of severity; linear over the range, no saturation.
Between-seed spread relative to the mean: 1% about 45%; 5% about 12%; 20% about 9%.

Gate 3 result: PASS. The 5% reference is -3.34 pp (expected, range -2.87 to -3.66); the baseline round-trip delta +0.30 pp [-0.13, +0.72] is 0.09 of it.
Item 4.1 (power): the 1% arm is resolvable against zero on all three seeds (bottom rung exists; population not resized), but a single 1% seed does
not estimate magnitude; 1% is reported as the three-seed mean with range and supports sign and existence claims only; magnitude and pricing
claims rest on 5% and 20%; H1 stays at 20% as written. The clean round trip is deterministic (acceptance item 1), so a defect arm compared to
the clean arm carries no apparatus noise; injection-seed sampling is the only randomness, and three seeds plus two holdouts measure it.
Exposure chain at 5%, within the denominator: about 1,047 panels, about 730 patients touched, about 138 lose the most recent reading,
about 80 change result (3.5% of the 2,268 denominator after exclusions).
Labeled: prespecified gate (decision 2026-12-08). These dry runs are apparatus calibration, not study results; the study's null-value condition
runs through the v2 chain after the freeze.
