# Seeds (sealed at the freeze tag; nothing below is generated or previewed before the tag)

| purpose | value | status |
|---|---|---|
| Core population (Synthea, pinned at Paper 1 commit d9d07a6e) | population seed 20261207 (scripts/gen_population.sh; 22,481 records) | generated 2026-12-07; the only population used before the tag |
| Core injection seeds (per condition: class x severity) | 2, 3, 4 | author decision 2026-12-14 (amended before the tag): three seeds, as item 4.1 states; seed 1 removed from the core because the splice-gate rows (2026-12-14) scored six core cells on it before the tag |
| Apparatus seeds (never core, never holdout) | 1, 99 | 1: dry simulations on direct FHIR (gates 3 and the CMS122 grid, with 2 and 3 before the core set was fixed), subset-equals-full check, splice gates; 99: pilot run 2026-12-13 |
| Patient-cluster bootstrap | 20261208, B = 2000 | fixed since 2026-12-08 |
| Holdout injection seeds | 11, 12 | SEALED: never used by any script before the tag; used once, after the core grid is reported |
| Holdout population | Synthea population seed 20261220, same pin, same size target (20,000), generated only after the core grid is reported | SEALED: not generated, not previewed |

Rule: the holdout seeds are written here and in the registry before the tag and are not touched by any run until the core grid (108 rows) is
complete and its summary committed. Any run that uses a holdout seed before that point is a protocol violation and is reported as one.
Author confirmation 2026-12-14: the values above are the author's (core seeds set by the author on 2026-12-14; the rest proposed 2026-12-13 and accepted); nothing changes after the tag.
