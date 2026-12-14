# Acceptance checklist item 9: per-component delta machinery, 2026-12-14

scripts/bootstrap_components.py REF TEST 2000 20261208 (patient-cluster percentile bootstrap, union of ids, absent = zeros, clusters by base MRN).

| REF | TEST | DEN | DENEX | NUM | rate (pp) | reading |
|---|---|---|---|---|---|---|
| direct_cms165_all | rt_cm3_A_cms165 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | identical arms: exact zeros, degenerate intervals (no-change control) |
| direct_cms122_all | rt_cm3_A_cms122 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | same on the second measure |
| rt_cm3_A_cms165 | rt_r2only_A (structural arm: rules 1 and 2 only, no side channel, no rule 3) | 0 [0, 0] | -121 [-143, -101] | +85 [+69, +103] | +0.28 [-0.16, +0.69] | the procedure-based exclusion row is the only component that moves (ESRD exclusions not carried), with its downstream numerator gain; the rate interval includes zero (cancellation), which is why H1 is tested at component level |
Clusters 22,481 in every row. Written expectation (PROTOCOL item 9): identical arms zero everywhere; a structural arm non-zero only on the
procedure-based exclusion row and what follows from it. Met. Outputs: results/delta_rt_cm3_A_cms165.json, results/delta_rt_cm3_A_cms122.json,
results/delta_rt_r2only_A.json.
