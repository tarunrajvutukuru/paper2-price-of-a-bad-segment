#!/bin/bash
# H4 controls (PROTOCOL.md): on N clean bundles, (1) negative control: the clean set validated twice at every level, differential must be 0;
# (2) positive controls: the date control must be caught at every level, the gender control at the US Core and QI-Core levels but not base.
# Usage: bash scripts/run_h4_controls.sh N [CLEAN=cm5]   (N bundles, first N of the clean arm; output tools/validator/out/h4ctl_*, results/h4_ctl_*.json)
set -euo pipefail; cd "$(dirname "$0")/.."; N="$1"; CLEAN="${2:-cm5}"; O=tools/validator/out/h4ctl; rm -rf "$O"; mkdir -p "$O/clean"
for f in $(ls "pkgs/v2asm/$CLEAN/A" | head -n "$N"); do cp "pkgs/v2asm/$CLEAN/A/$f" "$O/clean/"; done
python3 scripts/make_h4_positive_controls.py "$O/clean" "$O/date" "$O/gender"
for LV in r4 uscore qicore; do
  for S in clean date gender; do python3 scripts/h4_levels.py "$LV" "$O/$S" "$O/${S}_$LV" > /dev/null; done
  bash scripts/run_validator.sh "$LV" "$O/clean_$LV" "$O/clean_${LV}_a.json"
  bash scripts/run_validator.sh "$LV" "$O/clean_$LV" "$O/clean_${LV}_b.json"
  bash scripts/run_validator.sh "$LV" "$O/date_$LV" "$O/date_$LV.json"
  bash scripts/run_validator.sh "$LV" "$O/gender_$LV" "$O/gender_$LV.json"
  python3 scripts/h4_differential.py "$O/clean_$LV" "$O/clean_${LV}_a.json" "$O/clean_$LV" "$O/clean_${LV}_b.json" "ctl_negative_$LV"
  python3 scripts/h4_differential.py "$O/clean_$LV" "$O/clean_${LV}_a.json" "$O/date_$LV" "$O/date_$LV.json" "ctl_date_$LV"
  python3 scripts/h4_differential.py "$O/clean_$LV" "$O/clean_${LV}_a.json" "$O/gender_$LV" "$O/gender_$LV.json" "ctl_gender_$LV"
done
