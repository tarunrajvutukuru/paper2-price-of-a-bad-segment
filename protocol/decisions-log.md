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
