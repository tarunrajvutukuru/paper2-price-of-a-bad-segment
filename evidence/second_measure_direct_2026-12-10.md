# Second-measure direct runs, 2026-12-10 (evidence for the 🟢 second-measure decision)

Engine fqm-execution 1.8.6, profile trust on, input pkgs/synthea/tag_all (22,481 tagged Synthea-direct bundles), period 2026-01-01 to 2026-12-31 (UTC), value sets expanded under VSAC manifest ecqm-fhir-update-2025 (evidence/valuesets_cms122_*.txt, evidence/valuesets_cms138_*.txt). Logs results/raw/run_second_measures.log; per-patient results/raw/score_direct_cms122_all/, score_direct_cms138_all/.

## CMS122FHIR v1.0.000 (single group), results/score_direct_cms122_all.json
IPP 1433, DEN 1433, DENEX 34, NUM 343, rate 0.2452 (inverse measure: lower is better), 757 s.

Numerator routes by engine statement verdict (scripts/cms122_routes.py, results/cms122_routes_direct_cms122_all.md), 1433 IPP patients, 0 missing:
| definition | patients |
|---|---|
| Has Most Recent Glycemic Status Assessment Without Result (route 1) | 0 |
| Has Most Recent Elevated Glycemic Status Assessment (route 2, > 9%) | 2 |
| Has No Record Of Glycemic Status Assessment (route 3) | 341 |
| Denominator Exclusions | 34 |
| Numerator | 343 |
Combinations: 1056 in none; 341 route 3 only; 34 DENEX only; 2 route 2 only.

Prediction written before the run (decisions-log 2026-12-10): route 1 near zero; routes 2 and 3 carry the numerator. Held for route 1 and 3; route 2 is 2 patients, far below any resolvable effect.

## CMS138FHIR v1.0.000 (three groups), read per group from the raw MeasureReports
| group | IPP | DEN | DENEX | NUM | rate |
|---|---|---|---|---|---|
| 1 screening | 2786 | 2786 | 57 | 2672 | 0.9791 |
| 2 cessation among users | 2786 | 4 | 0 | 0 | 0.0000 |
| 3 combined | 2786 | 2786 | 57 | 2668 | 0.9776 |
Pre-stated threshold (decisions-log, before the run): Denominator 2 >= 500 and Numerator 2 >= 100. Observed 4 and 0. CMS138 dropped.
Note: scripts/score_batches.py TOTAL line reports one group only (the last group written; here group 3). Correct for single-group measures; per-group totals to be added before any multi-group measure is scored for a result.

## Consequences recorded before any defect run
- The > 9% promotion mechanism (a defect replaces the most recent controlled reading with an earlier elevated one) is not evaluated on this source: 2 patients.
- Up mechanisms on CMS122: null value on the most recent assessment day moves a patient from the 1056 controlled into route 1; a lost message or lost laboratory category moves them into route 3. All realistic defects raise the CMS122 rate (worse on an inverse measure) while the same null-value defect lowers the CMS165 rate (worse). Sign test for CMS122 at 1% is on route 1; magnitude on 5% and 20%.
