# Protocol - Paper 2: The Price of a Bad Segment
Status: NOT FROZEN. Authoritative working protocol = Proposal v1.5 (living doc).
This file becomes the frozen protocol text at the OSF freeze; until then it is a pointer.
Git conventions: one commit per step; no amend; no force-push; tags are never moved - a wrong tag gets a new name.

## Repository layout (from 2026-12-06)
- docs/        handoffs, handout, brief, dated proposal snapshots (Claude Doc is the living copy)
- protocol/    PROTOCOL.md, decisions-log.md, numbers-registry.md, references/verified.md, condition-and-outcome registry (at freeze)
- scripts/     bundle builder, generator, injector, run scripts (nothing reported from an untagged script)
- evidence/    dated observations from run output; append-only
- results/     run outputs; raw files local only, summaries tracked
- pkgs/        measure packages, test cases, value-set bundles; gitignored (large, re-downloadable; versions recorded in evidence/)

## Pins (status as of 2026-12-06)
| Component | Pin | Status |
| --- | --- | --- |
| HL7 v2 to FHIR converter | LinuxForHealth hl7v2-fhir-converter 1.0.19; ZoneId set explicitly | Pinned |
| FHIR version | 4.0.1 (declared by both dQM packages) | Pinned, evidence/profile_versions_2026-12-06.txt |
| QI-Core | 6.0.0 (declared by both dQM packages); QICoreCommon 4.0.000 | Pinned, same evidence |
| US Core | version QI-Core 6.0.0 depends on | OPEN: read from the QI-Core 6.0.0 IG and stamp |
| Measure packages | CMS2FHIR-v1.0.000, CMS165FHIR-v1.0.000 (ONC CQM-8399 draft) | Pinned |
| VSAC value-set release | manifest ecqm-fhir-update-2025 (canonical http://cts.nlm.nih.gov/fhir/Library/ecqm-fhir-update-2025), applied to every $expand for both measures by scripts/build_bundle.py | Pinned 2026-12-07: CMS2 36/36 under it; ecqm-update-2025-05-08 and ecqm-update-2026-05-14 also 36/36 (evidence/testcases_cms2_*_2026-12-07.txt) |
| fqm-execution | 1.8.6 (Homebrew, /opt/homebrew/bin) on Node v26.13.1, run with --trust-meta-profile false (converter output carries no meta.profile; classification by content) | Pinned 2026-12-07; CMS2 36/36 and CMS165 deck 16/16 under the flag (evidence/testcases_*_trustfalse_2026-12-07.txt) |
| Synthea | synthetichealth/synthea commit d9d07a6eef91ee5144293b42ab64224d84d124f8 (Paper 1 build), jar sha256 in evidence/synthea_pin_2026-12-07.txt; population seed 20261207, clinician seed 20261207, reference date 2026-12-31, Virginia, FHIR only, 3-year history, scripts/gen_population.sh | Pinned 2026-12-07 |
| HL7 FHIR validator | version and IG packages for base R4, US Core, QI-Core 6.0.0 | OPEN: item 4.5 |

## Stage 4b: profile normalization (decided 2026-12-07, pre-freeze; evidence/converter_structure_2026-12-07.txt)
Rule: repair representation of a fact the message carried; never infer a fact the message did not carry. Applied identically to every arm; each rule reports counts per condition as a diagnostic.
1. BP panel assembly (scripts/normalize_bp.py): a systolic (8480-6) and diastolic (8462-4) Observation sharing subject, effectiveDateTime and encounter become one US Core blood-pressure panel (85354-9 with components). Unpaired readings are left and counted.
2. Encounter-type code-system repair: an Encounter.type coding with a code and no system, where the source PV1-4 carried an SCT or CPT identifier that the converter's fixed v2.6 parse discarded, gets that system re-attached. Counted.
Not permitted: deriving encounter type from patient class, service or location.
Round trip reported in two arms: A (repair applied; the instrument for experiments) and B (realistic table-0007 PV1-4 values; structural baseline, denominator expected 0).
Generator conventions: chronic problems as PPR^PC1 with PRB (status, verification, onset); encounter diagnoses may use DG1; blood pressure as two OBX in ORU^R01; all messages built with scripts/v2seg.py.
