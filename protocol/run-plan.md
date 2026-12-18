# Run plan (stage 6), written 2026-12-14 from measured timings; frozen at the tag

## 1. Unit of work
One injected stream = one class x one severity x one seed on the core clean arm (cm5, 22,481 records, 513,875 messages; cm3 re-assembled twice on 2026-12-15 after the receiver changes, identical in scoring each time: evidence/cm4_clean_arm_2026-12-15.md, evidence/cm5_clean_arm_2026-12-15.md). Each stream is scored
on both measures, so one stream yields two registry rows. Script: scripts/run_injected.sh LABEL CLS SEV SEED SCOPE [WORKERS] cm5. Label = <CLS><sev>s<seed>
(NV05s1). Every run writes results/raw/run_<LABEL>.json (timings, units, zone), results/score_rt_<LABEL>_<M>.{json,md},
results/compare_rt_cm5_A_<M>_vs_rt_<LABEL>_<M>.md and results/delta_rt_<LABEL>_<M>.json (component deltas with intervals, seed 20261208, B = 2000).
Raw MeasureReports are hashed and removed (retention rule); kept with --keep-raw for the holdout only.

## 2. Scope per class (what is converted, assembled and scored)
| class | conversion and assembly | scoring scope | basis |
|---|---|---|---|
| NV, CS (OBX-field) | touched folders only (identity-group closure), spliced with the clean bundles | IPP subset of the clean arm per measure (SCOPE=ipp) | spec section 7; subset-equals-full PASS 2026-12-14; pilot 2026-12-13 |
| DOB, MRG, SPL, NEG, TZa, TZb (full-population classes) | touched folders only, spliced | touched closure scored alone, clean arm's per-patient results reused elsewhere (SCOPE=touched) | subset-equals-full PASS; splice gate PASS per class 2026-12-14 (evidence/splice_gates_2026-12-14.md) |
| co-occurrence (CS + MRG at 20%) | the identity-group closure of the union of the two touched sets (the MRG side pulls in merge partners), not the union of the per-class sets | scored fully (SCOPE=both: full population and spliced, one both-ways comparison) since the stream is single and exploratory | reviewer condition 2026-12-14 |
TZb: sampled messages converted under America/Los_Angeles, the rest under America/New_York (spec amendment 2026-12-13).

## 3. Measured timings (core population, 4 workers, MacBook; evidence/subset_equals_full_2026-12-14.md, evidence/splice_gates_2026-12-14.md, evidence/pilot_run_2026-12-13.md)
| step | OBX classes | PID classes | TZ classes |
|---|---|---|---|
| inject | 1.5 to 2 min (NV 20%: 188 s) | 1.5 min | 3 to 5 min |
| convert touched folders | 20%: 8 min; 5%: 4 min | 20%: 4 min | 20%: 17 min |
| assemble touched folders | 20%: 11 min; 5%: 4 min | 20%: 4 to 7 min | 20%: 25 min |
| scoring | IPP subset, both measures: 6 min (measured) | touched closure, both measures: 5 to 8 min (estimated at 0.085 s per patient from the gate runs; measured in the first grid batch) | touched closure, both measures: about 15 min (same estimate) |
| compare and bootstrap | 1 min | 1 min | 1 min |
| per stream | 1%: ~10, 5%: ~16, 20%: ~30 min | 1%: ~8, 5%: ~12, 20%: ~20 min | 1%: ~12, 5%: ~25, 20%: ~60 min |
Reference points no longer on the critical path: full conversion 32 min, full assembly 41 min, full-population scoring of both measures 20 min.

## 4. Budget
Core (seeds 2, 3, 4): NV, CS: 2 x 3 seeds x (10 + 16 + 30) = 336 min; DOB, MRG, SPL: 3 x 3 x (8 + 12 + 20) = 360 min; TZb: 3 x (12 + 25 + 60) = 291 min.
Secondary and controls: TZa 20% seed 1 (60 min), NEG 20% seed 1 (20 min), co-occurrence 20% seed 1 with its both-ways gate (about 90 min).
Total about 19 h of unattended machine time: two overnight batches. Holdout: 6 classes x 3 severities x
2 seeds = 36 streams on the holdout population (about 11 h) after the holdout population is generated and its clean arm built (population
generation about 3 h, clean conversion and assembly 1 h 15, direct and round-trip scoring 40 min, both-ways splice gate repeated once per class
on the holdout clean arm, about 4 h). Holdout labels, fixed before the tag (2026-12-17): messages pkgs/v2/hold/A, clean arm pkgs/v2asm/hold/A with scoring label rt_hold_A, its own IPP id lists (results/raw/direct_ipp_ids_hold.txt, results/raw/direct_cms122_ipp_ids_hold.txt) from the direct scoring of the holdout source records; queue: MSGSRC=hold CLEAN=hold IPP_IDS_165=... IPP_IDS_122=... bash scripts/run_core_grid.sh "11 12" "holdout" (the 72 registry rows of tier holdout, 36 streams labelled h_*). Disk: a stream leaves about 1 to 3 GB (conversion and bundles of the touched closure); the queue removes
the conversion tree after scoring and keeps the bundles until the summary is committed; 108 GB free at the start.

## 5. Order and resumability
Streams run seed by seed (all classes and severities at seed 2, then 3, then 4), so that an interrupted grid is balanced across classes at
every point. The queue (scripts/run_core_grid.sh, to be written before the tag) reads the row list, skips any stream whose
results/raw/run_<LABEL>.json exists, and appends to results/raw/core_grid.log. A stream that fails is re-run once from scratch (rm of its
trees); a second failure is reported as a missing row, never patched by hand.

## 6. Pre-tag cells
The splice-gate rows (DOB, NEG, SPL, MRG, TZa, TZb at 20%, seed 1) were scored before the tag. Seed 1 was therefore removed from the core set
(author decision 2026-12-14, protocol/seeds.md: core seeds 2, 3, 4; seed 1 and 99 apparatus), so no core cell was observed before the tag. The
gate rows stay as acceptance-checklist evidence; the grid does not regenerate them.

## 7. What is reported from each stream
Per measure: the four population counts, the component deltas (DEN, DENEX, NUM) against the clean arm with 95% patient-cluster bootstrap
intervals, the rate delta in percentage points, exposure (units eligible, injected, touched folders, patients changed), the route split for
CMS122, and the run timings. Nothing is read from a holdout seed until the core grid summary is committed.
