#!/usr/bin/env bash
# c2+ gate run 2: assembly and scoring only, on the converted tree
# of 2026-12-16 09:59 (template sha256 ce2b3909...)
set -uo pipefail; cd "$(dirname "$0")/.."
LOG="evidence/c2_clean_gate_plus_2026-12-16.txt"; T1=$(date +%s)
H=$(git rev-parse --short HEAD)
echo "assembly and scoring restarted $(date '+%F %T') in ~/paper2; HEAD $H" | tee -a "$LOG"
rm -rf pkgs/v2asm/c2p pkgs/v2st0/c2p results/raw/assemble_c2p_A.jsonl
export CONV="pkgs/v2conv_c2/plus/cm3/A"
bash scripts/run_assemble_score.sh cm3 A c2p 4 pkgs/synthea/trim_all 2>&1 \
  | grep -E "assembly diagnostics|assemble:|TOTAL|NO_RECORD|score:|RESULT" | tee -a "$LOG"
echo "assemble + score: $(( $(date +%s) - T1 )) s" | tee -a "$LOG"
python3 scripts/c2_gate_table.py cm5 c2p "$CONV/r_steps.json" "c2+" | tee -a "$LOG"
echo "c2+ gate run 2 end $(date '+%F %T')" | tee -a "$LOG"
