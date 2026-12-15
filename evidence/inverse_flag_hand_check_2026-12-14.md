# Inverse-flag hand check and flat-benchmark deciles (acceptance checklist), 2026-12-14

Source: pkgs/benchmarks/2026 MIPS Quality Benchmarks_20261213.csv (stamped 2026-12-13, sha256 prefix c2bcbe0aff6d49f1), read by
scripts/benchmark_decile.py, which honours the file's Inverse column (inverse: lower rate is better, decile ranges descend).

| measure | collection type | inverse | benchmark type | average rate | decile 3 ... decile 10 |
|---|---|---|---|---|---|
| 001 (CMS122) | eCQM | Yes | Historical | 40.91 | 71.68-49.54, 49.53-36.73, 36.72-29.54, 29.53-24.86, 24.85-20.87, 20.86-17.19, 17.18-12.51, <= 12.50 |
| 001 (CMS122) | MIPS CQM | Yes | Historical (flat cut points) | 23.12 | 80.00-70.01, 70.00-60.01, 60.00-50.01, 50.00-40.01, 40.00-30.01, 30.00-20.01, 20.00-10.01, <= 10.00 |
| 236 (CMS165) | eCQM | No | Historical | 66.06 | 55.56-61.53, 61.54-65.60, 65.61-68.97, 68.98-71.99, 72.00-74.99, 75.00-78.69, 78.70-84.03, >= 84.04 |
| 236 (CMS165) | MIPS CQM | No | Historical (flat cut points) | 68.71 | 20.00-29.99, 30.00-39.99, 40.00-49.99, 50.00-59.99, 60.00-69.99, 70.00-79.99, 80.00-89.99, >= 90.00 |
The Medicare CQM collection type does not appear in this file for either measure; the ACO column for 001 (H3 decision 2026-12-13) therefore
cites the flat cut points above (identical for MIPS CQM and Part B claims) with the CY2027 rule and the 2026 user guide as the sources for their
use under the Medicare CQM collection type, and says so in Methods.

Worked examples (python3 scripts/benchmark_decile.py):
| measure | collection type | rate | decile | note |
|---|---|---|---|---|
| 001 | eCQM | 24.52 (clean arm CMS122 rate) | 7 | inverse: a lower rate places higher |
| 001 | eCQM | 28.83 (clean + the pilot's +4.31 pp, apparatus) | 6 | one decile lost |
| 001 | eCQM | 45.00 | 4 | above the average rate, below the median decile |
| 001 | eCQM | 9.00 | 10 | at or below 12.50 |
| 001 | MIPS CQM (flat) | 24.52 | 8 | 30.00-20.01 |
| 236 | eCQM | 64.81 (clean arm CMS165 rate) | 4 | not inverse |
| 236 | eCQM | 61.59 (clean + the pilot's -3.22 pp, apparatus) | 4 | same decile (range 61.54-65.60) |
| 236 | MIPS CQM (flat) | 64.81 | 7 | 60.00-69.99 |
Hand check of the inverse logic: for 001 the ranges descend with the decile (decile 3 is 71.68 to 49.54, decile 10 is <= 12.50), so a rate
that goes UP (more patients with poor control or no result) moves DOWN the deciles; the code places 24.52 in decile 7 and 28.83 in decile 6,
as reading the table by hand gives. Reading the file without the flag would place 24.52 in no range at all (no ascending decile contains it),
so the flag cannot be silently ignored by this code. Points conversion is left to the pricing stage (user guide text).
