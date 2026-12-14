# Subset reconversion equals full reconversion (injector spec section 7), 2026-12-14

scripts/run_subset_checks_all.sh (queue started 00:26 ET, done 13:04 ET); per class: scripts/run_subset_check.sh chk_<CLS>20s1 <CLS> 0.20 1.
One seed per class at 20% severity. Subset path: convert and assemble only the touched folders, splice with the clean arm's bundles (as
scripts/run_injected.sh does). Full path: convert the whole defective stream (513,875 messages; MRG 515,691 with the A40s) and assemble every
folder. Comparison in canonical form (scripts/canon_bundle.py): converter-minted ids tokenized by first appearance, Bundle.meta.lastUpdated
and the process-timestamp extension dropped, rule 1 panel ids rebuilt from the masked member ids, keys sorted; nothing else masked.
Sensitivity of the canonical form shown on the mini arm: every touched folder's defective bundle differs from its clean bundle.

| class | touched folders | full conversion | subset conversion | bundles (subset = full) | only subset | only full | differing | result | wall time |
|---|---|---|---|---|---|---|---|---|---|
| NV | 5,152 | 513,875 ok, 0 failed | 177,503 | 22,481 | 0 | 0 | 0 | PASS | 91 min |
| CS | 5,152 | 513,875 ok, 0 failed | 177,503 | 22,481 | 0 | 0 | 0 | PASS | 92 min |
| TZa | 13,201 | 513,875 ok, 0 failed | 350,189 | 22,481 | 0 | 0 | 0 | PASS | 116 min |
| TZb | 13,201 | 36,003 under America/Los_Angeles + 477,872 under America/New_York, 0 failed | 36,003 + 314,186 | 22,481 | 0 | 0 | 0 | PASS | 116 min |
| DOB | 3,632 | 513,875 ok, 0 failed | 86,309 | 22,481 | 0 | 0 | 0 | PASS | 82 min |
| MRG | 1,816 survivors (1,816 pairs; absorbed folders absent) | 515,691 ok, 0 failed | 88,125 | 20,665 (= 22,481 - 1,816 absorbed) | 0 | 0 | 0 | PASS | 78 min |
| SPL | 3,632 | 513,875 ok, 0 failed | 86,309 | 26,090 (= 22,481 + 3,609 split fragments; 23 touched patients had no post-cut message) | 0 | 0 | 0 | PASS | 84 min |
| NEG | 3,632 | 513,875 ok, 0 failed | 86,309 | 22,481 | 0 | 0 | 0 | PASS | 82 min |

What this establishes: (1) the identity-group closure rule is exact for every class, including merge (absorbed patients leave, none lost or
duplicated) and split (one unlinked fragment per split patient with a post-cut message); (2) assembly is deterministic over the whole population
(every untouched folder, 9,280 to 18,849 per class, came out canonically identical to the clean arm after a fresh conversion); (3) the converter
itself is deterministic apart from its minted ids and conversion timestamps.
Measured timings (full population, 4 workers): full conversion 27 to 32 min; full assembly 40 to 42 min; subset conversion at 20%: OBX classes
177,503 messages in about 8 min, PID classes 86,309 in about 5 min, TZ classes 350,189 in about 15 min; subset assembly 5 to 26 min; canonical
compare of 2 x 22,481 bundles 3.7 min.
First attempt (2026-12-13 20:37 to 2026-12-14 00:13) is discarded: the check script linked folders, which the converter's walk does not
follow, so the full path converted nothing (decisions-log 2026-12-14 00:20).
