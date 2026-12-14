# Acceptance checklist item 2: no-change injection control and injection inversion, 2026-12-13 (PASSED)

scripts/inject.py (commit 8262115) on the clean stream pkgs/v2/cm3/A (22,481 folders, 513,875 messages), severity 0.05, seed 1, each class once;
scripts/invert_injection.py re-derives the clean stream from the defective stream plus the manifest and compares byte for byte with the source
for every touched folder. Raw log: evidence/checklist_item2_injection_inversion_2026-12-13.txt. Blindness grep: imports are standard library only;
no path outside --src and --out is opened.

| class | eligible units | injected (5%) | manifest rows | touched folders | files compared | byte-identical | result |
|---|---|---|---|---|---|---|---|
| NONE (severity-0 path) | 0 | 0 | 0 | 0 | 0 | 0 | PASS (nothing written) |
| NV null value | 38,751 ORU messages | 1,938 | 3,232 | 1,602 | 78,866 | 78,866 | PASS |
| CS code-system swap | 38,751 | 1,938 | 5,170 | 1,602 | 78,866 | 78,866 | PASS |
| TZa wrong offset | 180,015 messages | 9,001 | 25,691 | 5,796 | 201,250 | 201,250 | PASS |
| DOB missing date of birth | 18,159 patients | 908 | 21,157 | 908 | 21,157 | 21,157 | PASS |
| SPL unmerged duplicate | 18,159 | 908 | 5,118 | 908 | 21,157 | 21,157 | PASS |
| MRG wrongful merge | 18,159 | 908 (454 pairs) | 10,698 | 908 | 21,157 | 21,157 | PASS |
| NEG negative control (PID-5) | 18,159 | 908 | 21,157 | 908 | 21,157 | 21,157 | PASS |
Same seed twice gives an identical stream (120-patient check). Whole run 17 minutes. Unmatched edits 0 in every class.
Note for the run plan: at 5% the value classes touch 7% of patients, the timezone class 26%, the patient classes 4%; subset reconversion is the
closure of touched identity groups (spec section 7) and is checked against full reconversion per class before the first grid run (stage 6).
