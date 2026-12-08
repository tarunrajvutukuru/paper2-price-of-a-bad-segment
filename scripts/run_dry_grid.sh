#!/bin/bash
# Gate 3 grid: null-value dry injection on Synthea-direct FHIR, IPP patients only (a value defect cannot change IPP, DEN or DENEX;
# shown on the whole population at 5% seed 1, results/compare_direct_cms165_all_vs_dry_null_s05_seed1.md).
# Usage: bash scripts/run_dry_grid.sh "0.01 0.05 0.20" "1 2 3"
set -euo pipefail; cd "$(dirname "$0")/.."
for sev in $1; do for seed in $2; do
  tag=$(printf "s%02d_seed%s" $(python3 -c "print(round($sev*100))") $seed); lab="null_${tag}"
  [ -f "results/score_dry_${lab}.md" ] && { echo "skip $lab (done)"; continue; }
  python3 scripts/dry_inject_null.py pkgs/synthea/tag_all "pkgs/dry/${lab}_ipp" $sev $seed "${lab}_ipp" --only-ids results/raw/direct_ipp_ids.txt | python3 -c "import json,sys;d=json.load(sys.stdin);print({k:d[k] for k in d if not k.endswith('_ids')})"
  python3 scripts/score_batches.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --patients "pkgs/dry/${lab}_ipp" --label "dry_${lab}" --batch 500 --workers 4 | grep TOTAL
  python3 scripts/compare_arms.py direct_cms165_all "dry_${lab}" --subset-to-test | grep -E "^\| (identical|numerator|IPP|exclusion|other|missing)"
  python3 scripts/bootstrap_delta.py direct_cms165_all "dry_${lab}" 2000 20261208
done; done
