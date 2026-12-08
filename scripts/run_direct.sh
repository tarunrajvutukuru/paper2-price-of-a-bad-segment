#!/bin/bash
# Synthea-direct CMS165 run over the whole study population: trim -> tag -> score (parallel batches). Unattended.
# Usage: bash scripts/run_direct.sh [workers]   ; log in results/raw/run_direct.log
set -euo pipefail
cd "$(dirname "$0")/.."
W="${1:-4}"
SRC=pkgs/synthea/pop20000_s20261207/fhir
TRIM=pkgs/synthea/trim_all; TAG=pkgs/synthea/tag_all
mkdir -p results/raw
{
  echo "start $(date -u +%FT%TZ)"
  [ -d "$TRIM" ] && [ "$(ls "$TRIM" | wc -l)" -ge 22481 ] || python3 scripts/trim_bundles.py "$SRC" "$TRIM"
  echo "trim done $(date -u +%FT%TZ)"
  [ -d "$TAG" ] && [ "$(ls "$TAG" | wc -l)" -ge 22481 ] || python3 scripts/tag_profiles.py "$TRIM" "$TAG" | tail -20
  echo "tag done $(date -u +%FT%TZ)"
  python3 scripts/score_batches.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --patients "$TAG" --label direct_cms165_all --batch 500 --workers "$W"
  echo "end $(date -u +%FT%TZ)"
} > results/raw/run_direct.log 2>&1
