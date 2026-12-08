#!/bin/bash
# Re-assemble (stage 0, 4b, 4c) from EXISTING converter output and re-score; no generation or conversion.
# Usage: bash scripts/run_assemble_score.sh SRC_LABEL ARM OUT_LABEL [WORKERS]
#   reads pkgs/v2/SRC_LABEL/ARM (messages) and pkgs/v2conv/SRC_LABEL/ARM; writes pkgs/v2asm/OUT_LABEL/ARM, pkgs/v2st0/OUT_LABEL/ARM, results/score_rt_OUT_LABEL_ARM
set -euo pipefail
cd "$(dirname "$0")/.."
SRC="$1"; ARM="$2"; OUT="$3"; W="${4:-4}"
V2="pkgs/v2/$SRC/$ARM"; CONV="pkgs/v2conv/$SRC/$ARM"; ASM="pkgs/v2asm/$OUT/$ARM"; ST0="pkgs/v2st0/$OUT/$ARM"
mkdir -p "$ASM" "$ST0" results/raw
T0=$(date +%s); : > "results/raw/assemble_${OUT}_${ARM}.jsonl"
for d in "$V2"/*/; do
  m=$(basename "$d")
  python3 scripts/assemble_patient.py "$d" "$CONV/$m" "$ASM/$m.json" "$ST0/$m.json" >> "results/raw/assemble_${OUT}_${ARM}.jsonl"
done
T1=$(date +%s); echo "assemble: $((T1-T0))s"
python3 scripts/score_batches.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --patients "$ASM" --label "rt_${OUT}_${ARM}" --batch 500 --workers "$W"
T2=$(date +%s); echo "score: $((T2-T1))s"
python3 scripts/invert_normalization.py "$ASM" "$ST0" | tee "evidence/invert_check_${OUT}_${ARM}.txt"
