#!/bin/bash
# Queue for the stage 6 subset-equals-full check: every class at 20% severity, seed 1 (one seed per class, spec section 7). Overnight.
cd "$(dirname "$0")/.."; : > results/raw/subset_checks_all.log
for CLS in NV CS TZa TZb DOB MRG SPL NEG; do
  echo "=== $CLS $(date '+%H:%M:%S')" | tee -a results/raw/subset_checks_all.log
  bash scripts/run_subset_check.sh "chk_${CLS}20s1" "$CLS" 0.20 1 2>&1 | tee -a results/raw/subset_checks_all.log
done
echo "=== done $(date '+%H:%M:%S')" | tee -a results/raw/subset_checks_all.log
