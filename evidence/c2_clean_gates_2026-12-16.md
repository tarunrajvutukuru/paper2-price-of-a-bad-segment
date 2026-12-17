# Second converter: clean-arm gates on the full stream (before the tag)

Stream: pkgs/v2/cm3/A, 22,481 patients, 513,875 messages (385,700 PPR^PC1, 88,217 ADT^A04, 38,751 ORU^R01, 1,207 ADT^A01). Reference: first converter clean arm cm5 (CMS165 2513/2513/245/1470; CMS122 1433/1433/34/343; rule 3 applied 385,700). Receiver unchanged; R steps as in evidence/c2_r_steps_mini_2026-12-15.md. Logs: evidence/c2_clean_gate_plus_2026-12-15_run1.txt, evidence/c2_clean_gate_shipped_2026-12-15.txt, evidence/c2_clean_gate_plus_2026-12-16.txt (run 2).

## c2-shipped (structural row: shipped templates only)
Conversion 810 s: 128,175 messages converted, 385,700 PPR untemplated (R5). Assembly: 18,162 of 22,481 patients hold any resource; 4,319 patients have PPR messages only and an empty bundle (no Patient resource), counted as "no record" and scored in no population (scorer rule of 2026-12-16; before it, batches holding an empty bundle failed and the fallback scored singles for 27 min without a total).
| measure | arm | IPP | DEN | DENEX | NUM |
|---|---|---|---|---|---|
| CMS165 | c1 (cm5) | 2513 | 2513 | 245 | 1470 |
| CMS165 | c2-shipped | 0 | 0 | 0 | 0 |
| CMS122 | c1 (cm5) | 1433 | 1433 | 34 | 343 |
| CMS122 | c2-shipped | 0 | 0 | 0 | 0 |
Rule 3 applied: 0 (no PRB Conditions exist). Headline for H5: the second converter untouched reaches an initial population of 0 on both measures on this stream.

## c2+ run 1 (template of 2026-12-15, sha256 32e4f368...)
Conversion 1,758 s, R steps 472 s, assembly 1,754 s, scoring about 1,600 s; 93 min in all. R-step counts: R1 513,875 / 217,599; R2 64,656; R3 51,840; R4 513,875; R5 0; R6 89,424 (every A01 and A04); R7 12,846 given, 51,810 skipped (BP ORUs without SPM-4). Rule 3 applied 385,700 in both arms.
| measure | arm | IPP | DEN | DENEX | NUM |
|---|---|---|---|---|---|
| CMS165 | c1 (cm5) | 2513 | 2513 | 245 | 1470 |
| CMS165 | c2+ run 1 | 2513 | 2513 | 213 | 1482 |
| CMS122 | c1 (cm5) | 1433 | 1433 | 34 | 343 |
| CMS122 | c2+ run 1 | 1433 | 1433 | 34 | 343 |
Trace (scripts/compare_arms.py, patient level): 22,449 identical; 32 "exclusion not carried" (20 uncontrolled, 12 controlled and therefore in the numerator); the numerator path itself identical for all 22,481 patients. Field-level diff of the 32 patients' Conditions and Encounters: the only substantive difference is Condition.abatementDateTime, present on 381 Conditions under c1 and absent under c2+; all 381 carry clinicalStatus resolved in both arms. Message field: PRB-9 (actual problem resolution date), which the first converter maps to abatementDateTime and the author template did not map. The 32 patients lose the pregnancy exclusion (46 "Normal pregnancy" problems arrive resolved with PRB-9 set); without an abatement the condition's end cannot be placed in the measurement period. Correction 2026-12-16: PRB-9 mapped to abatementDateTime; template sha256 ce2b3909...; run 2 started 09:59 with identity as the expectation.

## c2+ run 2 (template of 2026-12-16)
Conversion and R steps 2,448 s (R-step counts identical to run 1). Assembly first ran inside the iCloud-synced Desktop at about 2 min per patient (sync daemon stalling I/O) and was stopped; rerun in ~/paper2 (decisions-log 2026-12-16 22:15): assembly 2,313 s, scoring 556 s + 437 s.
| measure | arm | IPP | DEN | DENEX | NUM |
|---|---|---|---|---|---|
| CMS165 | c1 (cm5) | 2513 | 2513 | 245 | 1470 |
| CMS165 | c2+ run 2 | 2513 | 2513 | 245 | 1470 |
| CMS122 | c1 (cm5) | 1433 | 1433 | 34 | 343 |
| CMS122 | c2+ run 2 | 1433 | 1433 | 34 | 343 |
Patient level (scripts/compare_arms.py): 22,481 of 22,481 identical on both measures. Rule 3 applied 385,700 in both arms. Inversion check PASS. Gate passed: the c2+ clean arm reproduces the first converter's clean arm exactly; c2-shipped reaches IPP 0 on both measures.
