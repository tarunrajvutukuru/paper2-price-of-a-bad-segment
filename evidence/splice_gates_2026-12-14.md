# MeasureReport-level splice: per-class both-ways gate, 2026-12-14 (acceptance checklist)

scripts/run_splice_gates_all.sh (13:10 to 18:13 ET): every full-population class at 20%, seed 1, scripts/run_injected.sh SCOPE=both. For each
row and measure: full-population scoring of the spliced bundle set, and the spliced scoring (touched closure scored alone, scripts/splice_scores.py,
clean arm rt_cm3_A_<M> for every other patient); exact comparison per patient and per component (scripts/check_splice.py). Mini-arm rehearsal
(30 folders, MRG 50%): PASS on both measures, with CMS122 IPP moving 1 to 2 under the merge and the splice reproducing it.

| class | touched folders | new bundles | patients compared | CMS165 full counts (IPP/DEN/DENEX/NUM) | CMS122 full counts | differing (both measures) | result |
|---|---|---|---|---|---|---|---|
| DOB | 3,632 | 3,632 | 22,481 | 1999/1999/196/1176 | 1150/1150/30/277 | 0 | PASS |
| NEG | 3,632 | 3,632 | 22,481 | 2513/2513/245/1470 | 1433/1433/34/343 | 0 | PASS |
| SPL | 3,632 | 7,241 | 26,090 | 2240/2240/230/1313 | 1333/1333/33/322 | 0 | PASS |
| MRG | 3,632 (1,816 pairs) | 1,816 | 20,665 | 2498/2498/292/1471 | 1439/1439/44/307 | 0 | PASS |
| TZa | 13,201 | 13,201 | 22,481 | 2513/2513/245/1470 | 1433/1433/34/343 | 0 | PASS |
| TZb | 13,201 | 13,201 | 22,481 | 2513/2513/245/1470 | 1433/1433/34/343 | 0 | PASS |
Clean arm (rt_cm3_A): CMS165 2513/2513/245/1470; CMS122 1433/1433/34/343.

Consequence: every full-population class runs with SCOPE=touched in the grid. Timings per row at 20% (4 workers): PID classes inject 1.5 min,
convert 4 min, assemble 4 to 7 min, full scoring 19 to 20 min (not needed with the splice), touched scoring about 3 to 4 min; TZ classes
convert 17 min, assemble 25 min, touched scoring about 10 min.
Readings (apparatus rows, not results; direction table of 2026-12-13 predates them): NEG identical to clean on both measures (predicted null,
no basis); TZa and TZb identical to clean at 20% (pre-declared near null); DOB removes about the severity from both initial populations
(-20.4% and -19.8%); SPL removes 273 CMS165 and 100 CMS122 IPP patients; MRG raises DENEX on both measures (+47, +10) and lowers CMS122 NUM (-36).
TZa mechanism check (scripts/check_tza_offset.py, mini arm, BLOCK 127): the converter honours an explicit offset (all 183 edited messages carry
-08:00 on the edited fields; unedited fields and files keep the zone's -04:00/-05:00), so the TZa null is a property of the measures, not of
the converter.
Pre-tag note: these gate rows use seed 1 at 20%, which is a core-grid cell. Their counts were therefore seen before the freeze tag. Nothing in
the rules, the direction table or the analysis plan changes after them; they stay labelled apparatus; the same cells are regenerated after the
tag and must reproduce these counts exactly (determinism check). A non-core seed (as in the pilot, seed 99) should have been used; recorded as
an author error in the decisions log.
