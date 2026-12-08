# Step 3 decision: GO with conditions (author, 2026-12-08 14:26 ET)

## Criterion as written before any number existed (Proposal v1.7, 2026-12-03)
Round-trip loss small and CMS165 computes: GO. Round-trip loss comparable to a 5% defect, or CMS165 will not compute: stop and rethink.
NO-GO triggers: (1) CMS165 test cases fail undiagnosably; (2) clean round-trip rate differs from Synthea-direct by an amount comparable to the
expected effect of a 5% defect; (3) coverage under 50% for both measures. Pre-declared (section 3): the minimal generator does not carry the data
CMS165's exclusions need; expected uncovered logic until the full generator exists.

## Numbers (population 22,481; every patient compared; files in results/ and evidence/)
| quantity | value | source |
| --- | --- | --- |
| Synthea-direct | IPP 2513, DEN 2513, DENEX 245, NUM 1470, rate 0.6481 | results/score_direct_cms165_all.md |
| Clean round trip, arm A | IPP 2513, DEN 2513, DENEX 122, NUM 1557, rate 0.6512 | results/score_rt_full2r_A.md |
| Rate delta A minus direct | +0.30 pp, 95% patient-cluster bootstrap [-0.13, +0.72] pp (B=2000, seed 20261208) | evidence/baseline_delta_bootstrap_2026-12-08.txt |
| Patient level | 22,358 identical; 123 differ; 0 unexplained | results/compare_direct_cms165_all_vs_rt_full2_A.md |
| Where it dies (engine statement verdicts, all 123) | Denominator Exclusions only: ESRD Procedures 121, dementia medications 6, hospice services 2; SDE race/ethnicity 123 (no rate effect); nothing on IPP, encounter, diagnosis or BP path | results/where_it_dies_direct_vs_rt_full2r_A.md |
| Component deltas | IPP 0; DENEX -123 (-50.2% of exclusions, 4.9% of denominator); NUM +87 (+5.9%) | computed from the two score files |
| 5% reference, upper bound (to be replaced, condition 3) | 78 numerator patients, -3.26 pp; baseline is 0.09 of it | this file |
| Arm B (realistic PV1-4, no repair) | IPP 0: 100% of denominator lost; structural baseline, not the instrument | results/score_rt_full2_B.md |
| Trigger 1 | not fired (author deck 16/16; both arms score the full population) | evidence/testcases_cms165_author_deck_2026-12-07.txt |
| Trigger 2, literal (rate) | not fired | above |
| Trigger 2, component reading | exclusion component 50% blind by a pre-declared coverage gap; resolved by gate 1 | above |
| Trigger 3 | cannot be evaluated today (matrix not built); stays live (gate 4) | |

## Independent review (context-free chat, 2026-12-08): GO with conditions
Pushbacks accepted: the 5% reference is an upper bound and must become an expected effect; 0.30 pp is partly cancellation (87/123 = 70.7% controlled
vs 64.8% base rate), so the gate is component-level and pass/fail; the author-authored CMS165 deck proves consistency, not correctness; arm B changes
Methods (repair step is a receiver policy) and possibly adds a structural finding; "independent runs" is a determinism check, not independence;
coverage matrix before the gate rerun.

## Decision
GO on step 4 (build). The freeze (item 4.9) is conditional on five gates, each pass/fail with its output in evidence/:
1. Gate rerun: clean round-trip control on the full generator, whole population, same comparison and where-it-dies tables; pass = every remaining
   patient-level difference named and on no path a defect class acts on (component level, not rate level).
2. Independent re-implementation of the CMS165 populations from the measure narrative (not from the CQL) over the Synthea FHIR; pass = reproduces
   IPP 2513, DENEX 245, NUM 1470 on this population (upgrades item 4.9a).
3. The 5% reference redefined as an expected effect: dry null-value injection at 5% on the Synthea-direct FHIR scored by the engine; the 1% arm's
   resolvability settled in the power calculation (item 4.1) with the bootstrap SE (about 1 pp at this denominator).
4. Coverage matrix: partial version written before the full generator; completed before gate 1; trigger 3 evaluated then.
5. Repair step (stage 4b rule 2) declared a receiver policy in Methods; arm B's reporting (row or paragraph) decided before freeze.
Post hoc change logged, conservative direction: trigger 2 tightened from rate level to component level for the gate. Loosening would not be allowed.
Additions to item 4.3 from the attribution: PR1 procedures, RXE/RXA medications, hospice encounters, PID-10 race, PID-22 ethnicity.
