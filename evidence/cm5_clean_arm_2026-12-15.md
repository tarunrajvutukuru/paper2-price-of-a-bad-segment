# Clean arm cm5 (stage 0 Organization collapse; stage 4c observation rule), 2026-12-15

scripts/run_assemble_score.sh cm3 A cm5 4 pkgs/synthea/trim_all. Assembly 2,500 s; scoring 612 s + 505 s.
Diagnostics identical to cm3 and cm4 in every previous key; new key organizations_collapsed 491,394 (513,875 delivered, one kept per patient
bundle; 22,481 kept); rule3_applied 385,700.
CMS165 2513/2513/245/1470, CMS122 1433/1433/34/343; 22,481 of 22,481 patients identical to cm4 (and so to cm3 and the direct scoring) on both
measures. Inversion: inverse equals stage 0 for 22,481 of 22,481, RESULT PASS.
Validator origin split on the five sample patients from cm5 (evidence/validator_error_origins_cm5_2026-12-15.md): converter-origin kinds 20;
assembly-origin kinds 4 (from 10 before the three receiver changes): the Patient fullUrl around the converter's id (apparatus), and three
"unable to find a profile match" kinds on referenced Encounter, Organization and Condition resources, tested next by stripping the converter's
extensions (evidence/validator_profile_match_test_2026-12-15.md).
cm5 is the clean arm for the grid.
