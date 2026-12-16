#!/usr/bin/env bash
# c2+ clean-arm gate (PROTOCOL H5 amendment item 3): convert the clean stream with the
# second converter (shipped templates plus the author PPR_PC1 template), apply the R steps,
# run the unchanged receiver, score both measures, print the four components beside the
# first converter's clean arm with the rule 3 counts of both arms.
# Usage: bash scripts/run_c2_clean_gate.sh [MSGSRC=cm3] [REF=cm5] [MODE=plus|shipped]  (shipped = structural row c2-shipped)
set -uo pipefail
cd "$(dirname "$0")/.."
MSGSRC="${1:-cm3}"; REF="${2:-cm5}"; MODE="${3:-plus}"; OUT="c2p"; [ "$MODE" = "shipped" ] && OUT="c2s"
LOG="evidence/c2_clean_gate_${MODE}_$(date +%F).txt"; T0=$(date +%s)
H=$(git rev-parse --short HEAD)
echo "c2+ clean gate start $(date '+%F %T'); messages pkgs/v2/$MSGSRC/A; reference $REF; HEAD $H" | tee "$LOG"
bash scripts/run_convert_c2.sh "$MSGSRC" A "$MODE" 2>&1 | tee -a "$LOG"
T1=$(date +%s); echo "conversion + R steps: $((T1-T0)) s" | tee -a "$LOG"
rm -rf "pkgs/v2asm/$OUT" "pkgs/v2st0/$OUT"
export CONV="pkgs/v2conv_c2/$MODE/$MSGSRC/A"
bash scripts/run_assemble_score.sh "$MSGSRC" A "$OUT" 4 pkgs/synthea/trim_all 2>&1 \
  | grep -E "assembly diagnostics|assemble:|TOTAL|score:|RESULT" | tee -a "$LOG"
T2=$(date +%s); echo "assemble + score: $((T2-T1)) s; total $((T2-T0)) s" | tee -a "$LOG"
ARM="c2+"; [ "$MODE" = "shipped" ] && ARM="c2-shipped"; python3 scripts/c2_gate_table.py "$REF" "$OUT" "$CONV/r_steps.json" "$ARM" | tee -a "$LOG"
echo "c2+ clean gate end $(date '+%F %T')" | tee -a "$LOG"
