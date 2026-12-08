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
| fqm-execution | 1.8.6 (Homebrew, /opt/homebrew/bin) on Node v26.13.1 | Pinned 2026-12-07 (evidence/engine_pin_2026-12-07.txt); sandbox 1.4.1 retired as reference |
| Synthea | release version and jar SHA-256 | OPEN: before item 2.4 |
| HL7 FHIR validator | version and IG packages for base R4, US Core, QI-Core 6.0.0 | OPEN: item 4.5 |
