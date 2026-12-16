#!/bin/bash
# Re-assemble (stage 0, 4b, 4c, 4d) from EXISTING converter output and re-score both measures; no generation or conversion.
# Usage: bash scripts/run_assemble_score.sh SRC_LABEL ARM OUT_LABEL [WORKERS] [SYNTHEA_SRC_DIR]
#   SYNTHEA_SRC_DIR (optional): enables stage 4d, the clean side channel, from the Synthea source bundles (index built once)
#   reads pkgs/v2/SRC_LABEL/ARM (messages) and pkgs/v2conv/SRC_LABEL/ARM; writes pkgs/v2asm/OUT_LABEL/ARM, pkgs/v2st0/OUT_LABEL/ARM, results/score_rt_OUT_LABEL_ARM
set -euo pipefail
cd "$(dirname "$0")/.."
SRC="$1"; ARM="$2"; OUT="$3"; W="${4:-4}"; SYN="${5:-}"
V2="pkgs/v2/$SRC/$ARM"; CONV="${CONV:-pkgs/v2conv/$SRC/$ARM}"; ASM="pkgs/v2asm/$OUT/$ARM"; ST0="pkgs/v2st0/$OUT/$ARM"
mkdir -p "$ASM" "$ST0" results/raw
T0=$(date +%s); : > "results/raw/assemble_${OUT}_${ARM}.jsonl"
IDX=""; if [ -n "$SYN" ]; then IDX="results/raw/synthea_index.json"; [ -s "$IDX" ] || python3 scripts/build_src_index.py "$SYN" "$IDX"; fi   # index reused when present (2026-12-14)
for d in "$V2"/*/; do
  m=$(basename "$d")
  python3 scripts/assemble_patient.py "$d" "$CONV/$m" "$ASM/$m.json" "$ST0/$m.json" $IDX >> "results/raw/assemble_${OUT}_${ARM}.jsonl"
done
T1=$(date +%s); echo "assemble: $((T1-T0))s"
python3 - "results/raw/assemble_${OUT}_${ARM}.jsonl" <<'PY'
import json, sys
rows=[json.loads(l) for l in open(sys.argv[1]) if l.strip()]
keys=["messages","converted","convert_errors","dropped_identity","patients_in_group","patients_retired","side_channel_sources","encounters_in","encounters_merged","bp_panels","bp_unpaired","enc_type_repaired","side_channel_added","side_channel_encounter_refs_dropped","side_channel_source_missing"]
print("assembly diagnostics over", len(rows), "patients:", json.dumps({k:sum(r.get(k,0) for r in rows) for k in keys}))
PY
python3 scripts/score_batches.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --patients "$ASM" --label "rt_${OUT}_${ARM}_cms165" --batch 500 --workers "$W" | grep TOTAL
python3 scripts/score_batches.py --bundle pkgs/cms122_ecqm-fhir-update-2025.json --patients "$ASM" --label "rt_${OUT}_${ARM}_cms122" --batch 500 --workers "$W" | grep TOTAL
T2=$(date +%s); echo "score: $((T2-T1))s"
python3 scripts/invert_normalization.py "$ASM" "$ST0" | tee "evidence/invert_check_${OUT}_${ARM}.txt"
