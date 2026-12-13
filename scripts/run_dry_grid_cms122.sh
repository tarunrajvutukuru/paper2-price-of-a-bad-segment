#!/bin/bash
# CMS122 dry null-value grid (freeze-order item 3 for CMS122, 2026-12-12): null the HbA1c result (4548-4) on Synthea-direct FHIR,
# direct-IPP patients only (a value defect cannot change IPP, DEN or DENEX). Same seeds and severities as gate 3.
# Usage: bash scripts/run_dry_grid_cms122.sh "0.01 0.05 0.20" "1 2 3"
set -euo pipefail; cd "$(dirname "$0")/.."
python3 -c "import json;pp=json.load(open('results/raw/score_direct_cms122_all/per_patient.json'));open('results/raw/direct_cms122_ipp_ids.txt','w').write('\n'.join(k.split('/')[-1] for k,v in pp.items() if v.get('initial-population')))"
for sev in $1; do for seed in $2; do
  tag=$(printf "s%02d_seed%s" $(python3 -c "print(round($sev*100))") $seed); lab="a1c_${tag}"
  [ -f "results/score_dry_${lab}.md" ] && { echo "skip $lab (done)"; continue; }
  python3 scripts/dry_inject_null.py pkgs/synthea/tag_all "pkgs/dry/${lab}_ipp" $sev $seed "${lab}_ipp" --only-ids results/raw/direct_cms122_ipp_ids.txt --code 4548-4 | python3 -c "import json,sys;d=json.load(sys.stdin);print({k:d[k] for k in d if not k.endswith('_ids')})"
  python3 scripts/score_batches.py --bundle pkgs/cms122_ecqm-fhir-update-2025.json --patients "pkgs/dry/${lab}_ipp" --label "dry_${lab}" --batch 500 --workers 4 | grep TOTAL
  python3 scripts/compare_arms.py direct_cms122_all "dry_${lab}" --subset-to-test | grep -E "^\| (identical|numerator|IPP|exclusion|other|missing)"
  python3 scripts/bootstrap_delta.py direct_cms122_all "dry_${lab}" 2000 20261208
done; done
