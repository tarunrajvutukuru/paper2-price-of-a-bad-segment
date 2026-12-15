# Clean arm cm4 (side channel after the 2026-12-14 change), 2026-12-15

scripts/run_assemble_score.sh cm3 A cm4 4 pkgs/synthea/trim_all: re-assembly from the cm3 converter output with the side channel dropping
Location references and keeping requester as display text only. Assembly 2,511 s; scoring 667 s + 521 s.
Assembly diagnostics identical to cm3 in every counted key (513,875 messages; 190,920 Encounters collapsed; 25,905 panels; 322,955 Encounter
code systems; 1,636,717 side-channel resources; 651,007 encounter references dropped; 0 sources missing).
CMS165 2513/2513/245/1470 (rate 0.6481), CMS122 1433/1433/34/343 (rate 0.2452): identical to cm3 and to the direct scoring, 22,481 of 22,481
patients identical on both measures; every component delta +0.00 [+0.00, +0.00].
Inversion (scripts/invert_normalization.py): 25,905 panels removed, inverse equals stage 0 for 22,481 of 22,481, RESULT PASS.
Consequence: cm4 is the clean arm for the grid (protocol/run-plan.md); the subset-equals-full and splice-gate results obtained against cm3
carry over, since cm4's per-patient results equal cm3's on both measures. rule3_applied is not in the per-run diagnostic keys printed by this
script; it is 385,700 in results/raw/assemble_cm4_A.jsonl as in cm3.
