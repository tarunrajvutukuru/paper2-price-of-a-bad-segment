# CMS122 through the v2 route: structural loss and its cause (2026-12-12 to 13)

## Observation
Clean round trip cm2 (generator with HbA1c ORU + SPM-4, join-rule stage 0, side channel; converter 1.0.19; 513,875 messages, 0 failed):
CMS165 IPP 2513 DEN 2513 DENEX 245 NUM 1470, 22,481/22,481 identical to direct; inverse PASS.
CMS122 IPP 0 DEN 0 DENEX 0 NUM 0; 1,433 "IPP lost in test"; every route definition 0 (results/cms122_routes_rt_cm2_A_cms122.md).

## Facts
1. Synthea labels every Condition category encounter-diagnosis (chronic ones included) with clinicalStatus active; stage 4c tags them
   qicore-condition-encounter-diagnosis; CMS122's IPP reads [ConditionEncounterDiagnosis: "Diabetes"] only (CMS165 reads the
   problem-list route too, which is why it never showed this).
2. The generator sends chronic conditions as PPR/PRB (problem list) and a DG1 only on the encounter the Condition references (the
   diagnosing visit; in 2026 for 6 of the first 300 IPP patients). The converter writes category problem-list-item for PRB and
   encounter-diagnosis for DG1; clinicalStatus only from PRB-14/PRB-9 (Condition.yml at commit 4e104e5), never for DG1.
3. Engine check (scripts/check_condition_status.py, corrected 2026-12-13 to edit every Condition in the 774-code Diabetes value set;
   the first version missed a retinopathy Condition and was discarded), patient 000b4426, CMS122 under the pinned manifest:
   v0 as is IPP 1; v1 clinicalStatus removed IPP 0; v2 problem-list category and profile only IPP 0; v3 both categories and
   profiles with status kept IPP 1 (evidence/condition_status_check_2026-12-13.txt).

## Reading
A chronic diagnosis delivered by HL7 v2 is invisible to CMS122 under this converter on both routes it can take: as a problem (PRB),
because the measure reads encounter diagnoses only; as a visit diagnosis (DG1), because the converter writes no clinical status and the
measure's prevalenceInterval() then cannot overlap the year. Structural loss, 100% of the denominator, same shape as arm B on CMS165.

## Options for the clean-arm decision (author with the independent reviewer; none chosen as of 2026-12-13 00:50 ET)
- A. Visit diagnoses by DG1 on every in-year encounter: rejected on the bright line, the receiver would have to invent the status (v1 = 0).
- B. Receiver rule 3: a problem-list Condition delivered with a PRB-14 status is also classed as an encounter diagnosis (both categories,
  both profiles; v3 = 1). The fact travelled in the message; the FHIR category is the receiver's representation, same family as rule 2.
  The native-representation result (IPP 0) stays in the paper as CMS122's structural-loss row.
- C. CMS122 reported as structurally dead through v2; the graded defect grid runs on CMS165 only.

## CMS122 dry null grid (freeze-order item 3 for CMS122), 2026-12-13, scripts/run_dry_grid_cms122.sh, direct-IPP patients (1,433), HbA1c 4548-4
| severity | seed | results nulled | exposed | last-day hit | NUM | delta pp | 95% bootstrap |
|---|---|---|---|---|---|---|---|
| 1% | 1 | 155 | 133 | 9 | 352 | +0.64 | [+0.28, +1.07] |
| 1% | 2 | 155 | 137 | 7 | 349 | +0.43 | [+0.14, +0.79] |
| 1% | 3 | 155 | 133 | 13 | 356 | +0.93 | [+0.50, +1.49] |
| 5% | 1 | 773 | 436 | 63 | 405 | +4.43 | [+3.36, +5.52] |
| 5% | 2 | 773 | 437 | 57 | 398 | +3.93 | [+2.94, +5.01] |
| 5% | 3 | 773 | 414 | 46 | 385 | +3.00 | [+2.09, +3.94] |
| 20% | 1 | 3091 | 822 | 230 | 569 | +16.15 | [+14.32, +18.07] |
| 20% | 2 | 3091 | 844 | 221 | 558 | +15.37 | [+13.52, +17.37] |
| 20% | 3 | 3091 | 840 | 211 | 543 | +14.30 | [+12.55, +16.13] |
IPP 1433, DEN 1433, DENEX 34 unchanged in all nine; every change a numerator gain through route 1; changed patients equal the
last-day-hit counts exactly; every interval excludes zero (1% included); means +0.67, +3.79, +15.27 pp; about 0.75 pp per point of
severity (CMS165: 0.66 to 0.69, opposite sign). Seed spread widest at 1%, as predicted 2026-12-10.
