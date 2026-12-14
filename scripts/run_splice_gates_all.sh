#!/bin/bash
# Per-class gate for the MeasureReport-level splice (run plan 2026-12-14; reviewer condition: once per class at 20%, exact per patient and
# component). Every full-population class (TZa, TZb, DOB, MRG, SPL, NEG) at 20%, seed 1, SCOPE=both. Overnight; log in results/raw/splice_gates_all.log.
cd "$(dirname "$0")/.."; : > results/raw/splice_gates_all.log
for CLS in DOB NEG SPL MRG TZa TZb; do
  echo "=== $CLS $(date '+%H:%M:%S')" | tee -a results/raw/splice_gates_all.log
  bash scripts/run_injected.sh "gate_${CLS}20s1" "$CLS" 0.20 1 both 2>&1 | tee -a results/raw/splice_gates_all.log
  rm -rf "pkgs/v2conv/inj_gate_${CLS}20s1"
done
echo "=== done $(date '+%H:%M:%S')" | tee -a results/raw/splice_gates_all.log
