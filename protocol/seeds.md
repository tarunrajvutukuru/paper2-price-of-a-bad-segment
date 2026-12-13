# Seeds (sealed at the freeze tag; nothing below is generated or previewed before the tag)

| purpose | value | status |
|---|---|---|
| Core population (Synthea, pinned at Paper 1 commit d9d07a6e) | population seed 20261207 (scripts/gen_population.sh; 22,481 records) | generated 2026-12-07; the only population used before the tag |
| Core injection seeds (per condition: class x severity x measure) | 1, 2, 3, 4, 5 | 1 to 3 were used by the dry simulations on direct FHIR (gates 3 and the CMS122 grid), which are apparatus calibration, not study runs; the injector has not run with any of them |
| Patient-cluster bootstrap | 20261208, B = 2000 | fixed since 2026-12-08 |
| Holdout injection seeds | 11, 12 | SEALED: never used by any script before the tag; used once, after the core grid is reported |
| Holdout population | Synthea population seed 20261220, same pin, same size target (20,000), generated only after the core grid is reported | SEALED: not generated, not previewed |

Rule: the holdout seeds are written here and in the registry before the tag and are not touched by any run until the core grid (150 rows) is
complete and its summary committed. Any run that uses a holdout seed before that point is a protocol violation and is reported as one.
Author confirmation at the tag: the values above are the author's; the mentor proposed them on 2026-12-13 and they can be changed by the author
before the tag, never after.
