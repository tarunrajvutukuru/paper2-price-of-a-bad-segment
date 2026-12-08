# Decisions Log (date | change | reason)
2026-11-04 | Measure 370 dropped, CMS165 substituted | KT1: 0 depression Conditions, no PHQ-9 remission patterns in default Synthea
2026-11-04 | Measure editions set to FHIR dQM packages CMS2FHIR-v1.0.000, CMS165FHIR-v1.0.000 | QDM editions not executable on fqm-execution
2026-11-05 | Novelty claim narrowed to cross-layer chain | Johnson et al. 2017 identified as closest prior work
2026-11-16 | Repo created; Paper 1 process rules adopted into Proposal v1.5; holdout seeds not generated until confirmatory stage | see chat record

## 2026-12-06
- GO on step 2 (de-risking) given by the author; GO on the full study deferred to step 3 (round-trip number from item 2.6).
- Scope per Proposal v1.7 (Claude Doc): all five defect classes core; cut order third measure, co-occurrence, second converter; co-occurrence pair = code-system swap plus missing DOB; H2 descriptive; H4 graded at base R4 / US Core / QI-Core 6.0.0; ACO dollars framing conditional on author reading the CY2026 PFS final rule; population sized by a pre-freeze power calculation; seed = injection seed on one fixed population, one holdout population.
- Item 2.1 closed: 1-of-36 mismatch is unpinned value-set expansion, not the engine (evidence/diff_diagnosis_2026-12-06.txt). Value sets will be expanded under a pinned VSAC manifest; earlier 35 passes are provisional until re-run.
- Repository restructured into docs/ protocol/ scripts/ evidence/ results/; history preserved; tagged prefreeze-baseline-2026-12-06. No amend, no force-push, tags never moved.
- Independent timestamping (OSF registration, Zenodo deposit, public hash anchor) scheduled for the freeze tag, item 4.9.

## 2026-12-07
- Item 2.1 closed in full: CMS2FHIR 36/36 official test cases match under VSAC manifest ecqm-fhir-update-2025 (also 36/36 under ecqm-update-2025-05-08 and ecqm-update-2026-05-14). Pin = ecqm-fhir-update-2025, the FHIR dQM program's release. Bundle built by scripts/build_bundle.py (15 value sets: 12 population logic + 3 supplemental data elements); runner scripts/run_testcases.py. The 2026-11-16 result of 35/36 with default expansions is superseded.
- Observation: default $expand and manifest $expand differed in 8 of 12 population value sets; expansions must always be manifest-pinned.
- Item 2.3 closed: engine pinned at fqm-execution 1.8.6 / Node v26.13.1. CMS165FHIR bundle (33 value sets) built under the pinned manifest and executes without error.
- Finding: ONC CQM-8399 posted test decks only for CMS2, CMS506, CMS986, CMS996 (per the posted guide). CMS165 has no CMS answer key. Decision: author an author-authored CMS165 verification deck derived from the published population logic (new item 2.2b), label it as such in protocol and Limitations; add the asymmetry to the risk register. Same applies to CMS130 if admitted as third measure.
- Checkpoint 4 reads: CMS165 executes under pinned manifest and engine; verification deck pending (2.2b).
- Item 2.2b closed: author-authored CMS165 verification deck (tests/cms165_deck, 16 cases, scripts/make_cms165_deck.py) 16/16 MATCH at the pinned engine and manifest (evidence/testcases_cms165_author_deck_2026-12-07.txt). Label everywhere: derived from the published CQL by the author, not CMS-validated; shared misreadings would be invisible.
- Finding (deck case C15, confirmed from CQL): CMS165 reads blood pressure only as a US Core BP panel Observation with systolic and diastolic components. Two separate Observations score numerator 0. An OBX-per-value v2 conversion produces the split form. Session 4 must decide, before the minimal generator is written, how the panel form is produced in the round-trip (generator-side emission the converter preserves, or a documented post-converter assembly step applied identically to clean and defective arms). Pre-register whichever is chosen.
