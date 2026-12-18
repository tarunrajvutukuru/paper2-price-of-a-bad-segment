# Pre-freeze audit: written answers to the REVIEW lines (2026-12-17)

The audit (scripts/prefreeze_audit.py) marks as REVIEW what a script cannot judge. Each REVIEW is read by the author and answered here before the tag. Round 1 is evidence/prefreeze_audit_2026-12-17.md at b58627d (PASS 36, REVIEW 5, FAIL 2).

## FAIL lines of round 1 (fixed, not answered)
Both FAIL lines were one defect in the audit: it checked that evidence/INDEX.md exists before generating it later in the same run. The index is now generated first. No text changed for this.

## REVIEW answers
1. CMS2FHIR as a pinned measure, protocol/decisions-log.md line 4. Answer: a dated historic entry, kept as written; the replacement of CMS2 by CMS122 (2026-12-10) is logged and the pins table names CMS122 (fixed in round 1). The decisions log is not rewritten.
2. Bare "c2", 43 lines in PROTOCOL.md, direction-table.md and registry-block-a.md. Answer: each line was read. Every one names the second converter itself or its own probes, gates and R steps (the order of work in PROTOCOL's H5 section, the probe citations in the direction table, the "c2 behaviour probes" citations in the registry), which is the use the naming sentence in PROTOCOL's H5 section allows. The seven lines that meant the arm were changed to c2+ in round 1 (decisions-log 2026-12-17 20:45). Registry IDs keep the suffix -c2, which the naming sentence defines as arm c2+.
3. Regenerable data paths absent. Answer: pkgs/v2/sB, pkgs/v2/sSPM and pkgs/v2conv_c2/plus/sB are intermediates of the structural arms, removed for disk after their results were committed (decisions-log 2026-12-17 18:25); pkgs/v2/hold/A, pkgs/v2asm/hold/A and the two results/raw/*_hold.txt files are the holdout population's paths, sealed: they are not generated until the core grid is reported (PROTOCOL, run-plan); pkgs/dry is a path fragment inside a log line, not a cited file. All are regenerable from the tagged scripts and seeds.
4. Local ahead of GitHub. Answer: pushed before the tag (step 12); the audit is rerun after the push and must read 0 ahead.
5. Run-like evidence files not in the "Observed before the tag" list. Answer: all 16 were checked against the texts. Fifteen are named in their own section (PROTOCOL, decisions-log, methods-conventions, direction table, or the evidence file that reports them). One, evidence/dry_run_fresh_clone_2026-12-15.txt, was named nowhere; it is now named in "Observed before the tag". The audit now reports REVIEW only for a run-like file named in no text, and lists the others.

Round 2 and later rounds are recorded in evidence/prefreeze_audit_<date>.md, regenerated on each run.

## Dry run of record and the final round
Run 3 (evidence/dry_run_fresh_clone_2026-12-17_run3.txt, a fresh clone of 18790e3) passed every check with the clone's tree clean, exit 0, 162 s. After it the author chose the licenses (MIT for code, CC BY 4.0 for text) and a CITATION.cff, which adds files outside evidence/, so the dry run was repeated on the commit that holds them. The dry run of record is evidence/dry_run_fresh_clone_2026-12-17.txt from that repeat (the name carries the date of the run): its first line names the commit cloned. Runs 1 and 2 (evidence/dry_run_fresh_clone_2026-12-17_run1.txt, evidence/dry_run_fresh_clone_2026-12-17_run2.txt) stopped on defects of the dry-run script, logged with their causes in the decisions log; neither concerned a protocol rule, a pin or a result. Every commit after the cloned commit and before the tag changes files under evidence/ only (the dry-run log, this file, the audit report and the evidence index); the release notes give the command that shows it.
After the push, the "local equals GitHub" line reads 0 and 0; answer 4 above is then closed by the check itself.
