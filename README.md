# Paper 2: The Price of a Bad Segment

What one realistic HL7 v2 defect costs in MIPS quality points, measured on a synthetic population carried through a pinned v2-to-FHIR
converter and scored on two eCQMs. Independent research by Tarun Raj Vutukuru. Public and synthetic data only; no human-subjects data.

Protocol of record: docs/Paper2_Proposal_v1.8_draft_2026-12-08.pdf as amended by docs/Paper2_Proposal_v1.9_amendments_2026-12-15.md,
with protocol/PROTOCOL.md, protocol/direction-table.md, protocol/registry-block-a.md, protocol/seeds.md, protocol/run-plan.md,
protocol/injector-spec.md and protocol/methods-conventions.md. Every decision is dated in protocol/decisions-log.md; every run that
supports a claim has a file in evidence/.

## Layout
- scripts/      generator (gen_v2.py), injector (inject.py, inject_cooccurrence.py, invert_injection.py), receiver (assemble_patient.py,
                normalize_bp.py, tag_profiles.py, side_channel.py), scoring (score_batches.py, compare_arms.py, bootstrap_components.py,
                splice_scores.py), runners (run_injected.sh, run_core_grid.sh), validator (run_validator.sh, h4_*.py), checks
- tools/v2fhir/ Java wrapper around the pinned converter (Maven); tools/validator/ the HL7 validator jar (downloaded, not tracked)
- protocol/     the protocol files above; protocol/references/verified.md (stamped sources)
- evidence/     dated records of every control, gate and probe
- results/      summary tables (tracked) and raw outputs (results/raw, not tracked)
- tests/        fixtures: converter probes, join-rule proofs, the author-authored CMS165 deck
- pkgs/         generated and downloaded inputs, not tracked (see Setup)

## Setup (macOS; versions are pins, see protocol/PROTOCOL.md "Pins")
1. Java 17 and Maven: `cd tools/v2fhir && mvn -q package` builds tools/v2fhir/target/v2fhir.jar (LinuxForHealth hl7v2-fhir-converter 1.0.19).
2. Node v26 and fqm-execution 1.8.6 on the PATH (Homebrew: `brew install fqm-execution`).
3. Python 3.10 or later; the scripts use the standard library only (pikepdf and pypdf are used only by maintenance scripts).
4. VSAC API key in ~/.vsac_key (outside the repository).
5. Measure packages from the eCQI Resource Center into pkgs/cms165 and pkgs/cms122 (CMS165FHIR v1.0.000, CMS122FHIR v1.0.000), then
   `python3 scripts/build_bundle.py --measure-dir pkgs/cms165 --manifest ecqm-fhir-update-2025` (and cms122) to expand the value sets
   under the pinned manifest into pkgs/<measure>_ecqm-fhir-update-2025.json.
6. For the full reproduction: the pinned Synthea build (evidence/synthea_pin_2026-12-07.txt), `scripts/gen_population.sh` (population seed
   20261207; about 3 hours and 48 GB), then scripts/run_roundtrip2.sh for the clean arm and scripts/run_core_grid.sh for the grid.
7. HL7 FHIR validator 7.0.10 into tools/validator/validator_cli.jar for H4 (scripts/run_validator.sh).

`bash scripts/dry_run_fresh_clone.sh` runs steps 1, 2, 5 and the fixture-level checks on a fresh clone and compares with the committed
evidence; it does not regenerate the population.

## License
Code: MIT (LICENSE). Text, protocol and evidence: CC BY 4.0 (LICENSE-text.md). Third-party tools and measure content keep their own terms
and are fetched, not redistributed (LICENSE-text.md).
