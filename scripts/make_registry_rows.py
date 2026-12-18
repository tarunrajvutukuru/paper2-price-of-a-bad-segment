#!/usr/bin/env python3
"""Registry Block A: one row per run (class x severity x measure x seed) with a stable ID, scope, and the direction table's predicted cells.
Generated from protocol/injector-spec.md (classes, severities, seeds via protocol/seeds.md) and protocol/direction-table.md (predicted cells,
copied here by hand on 2026-12-15 and to be checked against that file by the author). Usage: python3 scripts/make_registry_rows.py
Writes protocol/registry-block-a.csv and protocol/registry-block-a.md. Status column is filled by the grid runner, never by hand."""
import csv
CORE = ["NV", "CS", "TZb", "DOB", "MRG", "SPL"]; SEV = ["01", "05", "20"]; MEAS = ["165", "122"]; SEEDS = [2, 3, 4]
NAMES = {"NV": "null value (OBX-5)", "CS": "code-system swap (OBX-3.3, OBR-4.3 LN to LNC)", "TZb": "timezone, receiver zone (graded)", "DOB": "missing date of birth (PID-7)",
         "MRG": "wrongful merge (A40)", "SPL": "unmerged duplicate (PID-3 after cut date)", "TZa": "timezone, wrong explicit offset (-0800)", "NEG": "negative control (PID-5 placeholder)",
         "CO": "co-occurrence CS + MRG"}
SCOPE = {"NV": "ipp", "CS": "ipp", "TZb": "touched", "DOB": "touched", "MRG": "touched", "SPL": "touched", "TZa": "touched", "NEG": "touched", "CO": "both"}
# predicted cells from protocol/direction-table.md (H1 test set, 2026-12-13): sign per component; "0" = predicted no change; "nb" = no basis; "near null" = pre-declared
PRED = {
 ("NV", "165"): "NUM down (reading lost, prior reading promoted); DEN 0; DENEX 0 [gate 3 dry grid 2026-12-08; pilot seed 99]",
 ("CS", "165"): "NUM down, about NV magnitude (a swapped BP and a nulled BP are the same event to the measure: reading absent, prior reading promoted) [reasoning from probes session 10; the grid tests the equality with NV]",
 ("TZb", "165"): "near null: predicted 0 on DEN, DENEX, NUM except at the year boundary [gate row TZb-20-165-s1; TZa offset probe]",
 ("DOB", "165"): "IPP, DEN, DENEX and NUM all down by about the severity; rate about unchanged (rate-neutral class) [gate row DOB-20-165-s1: IPP -20.4%]",
 ("MRG", "165"): "DEN down by the number of merges with both partners in the IPP; DENEX up by survivors importing exclusion data from outside the IPP; NUM mixed [join proof case 3; gate row MRG-20-165-s1: DENEX +47]",
 ("SPL", "165"): "IPP and DEN down (the original fragment loses its in-period qualifying encounter; the new fragment has no diagnosis); NUM down (panels follow the fragment) [join proof case 4; gate row SPL-20-165-s1: IPP -273]",
 ("NV", "122"): "NUM up via route 1 (no result on the most recent day); DEN 0; DENEX 0 [CMS122 dry grid 2026-12-12; pilot seed 99: route 1 = 60]",
 ("CS", "122"): "NUM up, small, via route 3 (a swapped HbA1c is invisible: the earlier result is promoted, or where it was the only in-period result the patient falls to route 3); contrast with NV (route 1, every hit); DEN 0; DENEX 0 [reasoning only]",
 ("TZb", "122"): "near null: predicted 0 on every component except at the year boundary [gate row TZb-20-122-s1]",
 ("DOB", "122"): "IPP, DEN, DENEX and NUM all down by about the severity; rate about unchanged (rate-neutral class) [gate row DOB-20-122-s1: IPP -19.8%]",
 ("MRG", "122"): "DEN down by the number of merges with both partners in the IPP; DENEX up by survivors importing exclusion data from outside the IPP; NUM down (a survivor without an assessment imports a partner's HbA1c and leaves the numerator; an absorbed numerator patient disappears) [gate row MRG-20-122-s1: NUM -36]",
 ("SPL", "122"): "IPP and DEN down (as CMS165); NUM up via route 3 among fragments remaining in the IPP (the results follow the fragment without the diagnosis) [join proof case 4; gate row SPL-20-122-s1: IPP -100]",
 ("TZa", "165"): "near null (secondary row) [gate row TZa-20-165-s1; offset probe]", ("TZa", "122"): "near null (secondary row) [gate row TZa-20-122-s1]",
 ("NEG", "165"): "predicted: identical to clean on every component (the measure does not read the name) [gate row NEG-20-165-s1: identical]",
 ("NEG", "122"): "predicted: identical to clean on every component [gate row NEG-20-122-s1: identical]",
 ("CO", "165"): "exploratory (H6): NUM down (CS acts alone); DEN down and DENEX up (MRG acts alone); component deltas equal the sum of the CS and MRG cells to within the overlap for unmerged patients (about 4% of either effect at 20%/20%); any larger departure is confined to merged pairs and reported as the interaction [spec section 5, amended 2026-12-15; reasoning only]",
 ("CO", "122"): "exploratory (H6): DEN down and DENEX up (MRG acts alone); NUM: CS small up and MRG down act together, net sign not predicted; additivity within the overlap for unmerged patients, departure confined to merged pairs reported as the interaction [spec section 5, amended 2026-12-15; reasoning only]"}
rows = []
for cls in CORE:
    for sev in SEV:
        for m in MEAS:
            for s in SEEDS:
                rows.append({"id": f"{cls}-{sev}-{m}-s{s}", "tier": "core", "class": cls, "class_name": NAMES[cls], "severity_pct": int(sev), "measure": "CMS" + m, "seed": s,
                             "scope": SCOPE[cls], "stream_label": f"{cls}{sev}s{s}", "predicted_cells": PRED[(cls, m)], "status": ""})
for s in (11, 12):  # holdout (seeds.md: sealed seeds 11, 12 on the holdout population 20261220, generated only after the core grid is reported);
    # rows written before the tag so the holdout's cells are prespecified; predicted cells identical to the core counterparts
    for cls in CORE:
        for sev in SEV:
            for m in MEAS:
                rows.append({"id": f"{cls}-{sev}-{m}-s{s}-h", "tier": "holdout", "class": cls, "class_name": NAMES[cls], "severity_pct": int(sev), "measure": "CMS" + m,
                             "seed": s, "scope": SCOPE[cls], "stream_label": f"h_{cls}{sev}s{s}", "predicted_cells": PRED[(cls, m)] + " [holdout: as the core row]", "status": ""})
for cls in ["TZa", "NEG", "CO"]:
    for m in MEAS:
        rows.append({"id": f"{cls}-20-{m}-s2", "tier": "secondary" if cls == "TZa" else ("control" if cls == "NEG" else "exploratory"), "class": cls, "class_name": NAMES[cls],
                     "severity_pct": 20, "measure": "CMS" + m, "seed": 2, "scope": SCOPE[cls], "stream_label": f"{cls}20s2", "predicted_cells": PRED[(cls, m)], "status": ""})
for cls in CORE:  # H5 second converter arm c2+ (PROTOCOL.md H5 amendment 2026-12-15): 20% on the core seeds, both measures, full-population scoring.
    # IDs keep the suffix -c2, which denotes arm c2+ (shipped templates plus the pinned author template); stream labels are the output labels of
    # scripts/run_injected_c2.sh (called with the label without the c2_ prefix). MRG is a structural row on c2+ (decisions-log 2026-12-17 12:35).
    for m in MEAS:
        for s in SEEDS:
            if cls == "MRG":
                tier, pred = "structural-c2+", ("structural: the second converter delivers the merge as a Linkage, which the receiver does not join on; "
                                                 "every patient identical to the c2+ clean arm [A40 probe 2026-12-17]")
            else:
                tier, pred = "secondary-c2+", ("H5 comparison row: same direction as the first converter's row [c2 behaviour probes 2026-12-17: no probe "
                                               "gives a reason to differ]; converter-dependent if sign or decile differs on all three seeds")
            rows.append({"id": f"{cls}-20-{m}-s{s}-c2", "tier": tier, "class": cls, "class_name": NAMES[cls], "severity_pct": 20, "measure": "CMS" + m, "seed": s,
                         "scope": "full", "stream_label": f"c2_{cls}20s{s}", "predicted_cells": pred, "status": ""})
with open("protocol/registry-block-a.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
md = ["# Registry Block A: run rows (generated by scripts/make_registry_rows.py; frozen at the tag)", "",
      f"Core rows {sum(1 for r in rows if r['tier']=='core')} (6 classes x 3 severities x 2 measures x seeds 2, 3, 4); secondary 2 (TZa); control 2 (NEG); exploratory 2 (co-occurrence); second converter arm c2+ 36 (6 classes x 20% x 2 measures x 3 seeds; ID suffix -c2 denotes arm c2+; 30 H5 comparison rows (tier secondary-c2+) and 6 MRG rows prespecified as structural (tier structural-c2+); full-population scoring; run after the holdout; 18 streams labelled c2_*). "
      "Streams: one per class x severity x seed, scored on both measures (57 streams). Scope per protocol/run-plan.md section 2. Predicted cells per protocol/direction-table.md. "
      "Holdout rows 72 (tier holdout: 6 classes x 3 severities x 2 measures x seeds 11, 12 on the holdout population 20261220; ID suffix -h; 36 streams labelled h_*), written before the tag with predicted cells identical to their core counterparts, not written after the core grid is seen. Streams in all: 57 first-converter, 36 holdout, 18 c2+ (111).", "",
      "Definitions. (a) \"Near null\" means predicted zero on every component; such cells are report-only under H1's pass clause and can neither pass nor fail it. "
      "(b) Every cell that cites a mechanism names in brackets the run it rests on (gate row id, join proof case, dry grid, probe) or says \"reasoning only\". "
      "(c) Gate rows are apparatus runs on seed 1 at 20% (evidence/splice_gates_2026-12-14.md); they are evidence that the machinery moves the cell, not results. "
      "(d) Predicted cells were refined on 2026-12-15 after the gate rows and before the tag (decisions-log 2026-12-15); nothing changes after the tag.", "",
      "| id | tier | class | severity % | measure | seed | scope | stream | predicted cells |", "|---|---|---|---|---|---|---|---|---|"]
md += [f"| {r['id']} | {r['tier']} | {r['class_name']} | {r['severity_pct']} | {r['measure']} | {r['seed']} | {r['scope']} | {r['stream_label']} | {r['predicted_cells']} |" for r in rows]
open("protocol/registry-block-a.md", "w").write("\n".join(md) + "\n"); print(f"rows {len(rows)}; streams {len({r['stream_label'] for r in rows})}")
