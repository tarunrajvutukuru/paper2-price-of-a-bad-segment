#!/usr/bin/env bash
set -uo pipefail; cd "$(dirname "$0")/.."
LOG="evidence/c2_clean_gate_shipped_2026-12-15.txt"; T1=$(date +%s)
echo "rescoring c2s $(date '+%F %T') after the empty-bundle patch (HEAD $(git rev-parse --short HEAD))" | tee -a "$LOG"
rm -rf results/raw/score_rt_c2s_A_cms165 results/raw/score_rt_c2s_A_cms122
for M in cms165 cms122; do
  python3 scripts/score_batches.py --bundle pkgs/${M}_ecqm-fhir-update-2025.json --patients pkgs/v2asm/c2s/A --label rt_c2s_A_$M --batch 500 --workers 4 | grep -E "TOTAL|NO_RECORD" | tee -a "$LOG"
done
echo "rescore: $(( $(date +%s) - T1 )) s" | tee -a "$LOG"
python3 scripts/c2_gate_table.py cm5 c2s pkgs/v2conv_c2/shipped/cm3/A/r_steps.json | tee -a "$LOG"
echo "c2-shipped gate end $(date '+%F %T')" | tee -a "$LOG"
