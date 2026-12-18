# Pre-freeze audit 2026-12-17, HEAD 827e4cd (scripts/prefreeze_audit.py)

| check | status | detail |
|---|---|---|
| A names: independent pre-check | PASS | none |
| A names: two thirds (outside correction notes) | PASS | none |
| A names: label c2) / suffix -c2) (old H5 naming) | PASS | none |
| A names: CMS2FHIR as a pinned measure | REVIEW | protocol/decisions-log.md:4 |
| A names: cm4 named as the clean arm | PASS | none |
| A names: bare 'c2' (read each: fine where it means the converter, not the arm) | REVIEW | 43 lines: protocol/PROTOCOL.md:176, protocol/PROTOCOL.md:199, protocol/PROTOCOL.md:201, protocol/PROTOCOL.md:202, protocol/PROTOCOL.md:204, protocol/PROTOCOL.md:206, protocol/PROTOCOL.md:207, protocol/PROTOCOL.md:208, protocol/PROTOCOL.md:209, protocol/PROTOCOL.md:243, protocol/direction-table.md:83, protocol/direction-table.md:84, protocol/direction-table.md:95, protocol/registry-block-a.md:195, protocol/registry-block-a.md:196 |
| B AI-tool names, tracked files at HEAD | PASS | none |
| B AI-tool names, any file in any commit | PASS | none |
| B AI-tool names, commit messages | PASS | none |
| C private term #1 (not printed) | PASS | files at HEAD 0; files in history 0; commit-message lines 0 |
| C private term #2 (not printed) | PASS | files at HEAD 0; files in history 0; commit-message lines 0 |
| C private term #3 (not printed) | PASS | files at HEAD 0; files in history 0; commit-message lines 0 |
| C private term #4 (not printed) | PASS | files at HEAD 0; files in history 0; commit-message lines 0 |
| C private term #5 (not printed) | PASS | files at HEAD 0; files in history 0; commit-message lines 0 |
| D cited paths exist (outside regenerable data) | PASS | all present |
| D cited regenerable data paths absent (pkgs/, results/raw) | REVIEW | pkgs/dry (in protocol/decisions-log.md); pkgs/v2/hold/A (in protocol/run-plan.md); pkgs/v2/sB (in protocol/decisions-log.md); pkgs/v2/sSPM (in protocol/decisions-log.md); pkgs/v2asm/hold/A (in protocol/run-plan.md); pkgs/v2conv_c2/plus/sB (in protocol/decisions-log.md); results/raw/direct_cms122_ipp_ids_hold.txt (in protocol/run-plan.md); results/raw/direct_ipp_ids_hold.txt (in protocol/run-plan.md) |
| E pin: author template v3 | PASS | e6e96e6946e754e2 |
| E pin: shipped template directory (916 files) | PASS | 916 files; dir hash b1abbd0fb1651482 (pinned prefix b1abbd0fb1651482; method: find . -type f / sort, sha256 per file, the list hashed) |
| E pin: validator jar 7.0.10 | PASS | ffbde7e60e6a949a |
| E pin: Synthea jar | PASS | ce69a14c66477ff8 |
| E pin: 2026 benchmark CSV | PASS | c2bcbe0aff6d49f1 |
| E pin: second converter commit | PASS | 5af2dcf |
| E pin: .NET SDK 8.0.428 | PASS | 8.0.428 |
| E pin: .NET runtime 8.0.34 | PASS | Microsoft.NETCore.App 8.0.34 [/Users/tarunrajvutukuru/.dotne |
| E pin: fqm-execution 1.8.6 | PASS | └── fqm-execution@1.8.6 |
| E pin: first converter dependency hl7v2-fhir-converter 1.0.19 (pom) | PASS | <version>1.0.19 |
| E pins table: measure packages row names CMS122 | PASS | / Measure packages / CMS122FHIR-v1.0.000 and CMS165FHIR-v1.0.000 (ONC CQM-8399 draft); CMS2FHIR-v1.0.000, pinned 2026-12-06, was replaced by |
| F core grid dry run | PASS | dry run: 57 streams |
| F H5 dry run | PASS | dry run: 18 streams |
| F holdout dry run (seeds 11, 12; sources not generated, as sealed) | PASS | dry run: 36 streams |
| G working tree clean (the audit's own two outputs excepted) | PASS | clean |
| G local equals GitHub | PASS | behind 0, ahead 0 (push before tagging) |
| G no blob over 20 MB in history | PASS | none |
| G pkgs/ ignored | PASS | pkgs/ in .gitignore |
| H verified.md: 27 rows, each stamped | PASS | all stamped |
| A registry: 222 rows; 108 core; 72 holdout; 30 secondary-c2+; 6 structural-c2+ (all MRG) | PASS | rows 222; tiers {'core': 108, 'holdout': 72, 'secondary': 2, 'control': 2, 'exploratory': 2, 'secondary-c2+': 30, 'structural-c2+': 6} |
| A c2-shipped in the structural-rows table and in no grid row | PASS | direction table yes; registry no |
| I no output of a core, H5 or holdout stream; nothing of the holdout population (20261220) | PASS | none |
| D 'Observed before the tag': every listed evidence file exists | PASS | 18 listed, all present |
| D evidence/INDEX.md generated, every evidence file listed | PASS | 132 files |
| D run-like evidence files named in no text (each must be named in 'Observed before the tag' or its own section) | PASS | none; 21 named in their own section, not in the list: c2_clean_gate_plus_2026-12-16.txt, c2_clean_gates_2026-12-16.md, cm4_clean_arm_2026-12-15.md, cm5_clean_arm_2026-12-15.md, cms122_v2_structural_loss_2026-12-13.md, dry_run_fresh_clone_2026-12-17.txt, dry_run_fresh_clone_2026-12-17_run1.txt, dry_run_fresh_clone_2026-12-17_run2.txt, dry_run_fresh_clone_2026-12-17_run3.txt, dry_run_fresh_clone_2026-12-17_run4.txt, dry_run_fresh_clone_2026-12-17_run5.txt, gate1_cms122_pass_2026-12-13.md, gate1_pass_2026-12-10.md, gate1_run1_2026-12-10.md, gate2_reimpl_cms122_2026-12-13.md, gate2_reimpl_cms165_2026-12-08.md, gate3_dry_null_2026-12-08.md, pilot_run_2026-12-13.md, run_structural_arms_c2_2026-12-17.txt, structural_arms_2026-12-13.md, subset_equals_full_2026-12-14.md |
| D registration text: 20 cited paths tracked at HEAD | PASS | all tracked |
| G decisions-log: 75 timed entries, none later than the commit that first holds it | PASS | all in order |
| G single author and committer in history (.mailmap applied) | PASS | authors 1; committers 1 |

PASS 41; REVIEW 3; FAIL 0. The tag waits until FAIL is 0 and every REVIEW is read and answered.
