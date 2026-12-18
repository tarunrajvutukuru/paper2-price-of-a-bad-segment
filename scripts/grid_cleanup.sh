#!/bin/bash
# Post-batch cleanup (run plan section 4, retention rule): removes a finished stream's injected messages and assembled bundles only when its
# component deltas for both measures are committed in git (results/delta_rt_<LABEL>_cms165.json and _cms122.json tracked and unchanged).
# Covers first-converter streams (pkgs/v2inj/<L>, pkgs/v2asm/inj_<L>) and c2+ streams (labels c2_*). The per-patient scores in results/raw
# and every committed summary are kept; a removed stream is rebuilt exactly by its runner and seed.
# Usage: bash scripts/grid_cleanup.sh            (dry: lists what would be removed and the space it holds)
#        APPLY=1 bash scripts/grid_cleanup.sh    (removes)
set -uo pipefail; cd "$(dirname "$0")/.."
n=0
for d in pkgs/v2inj/*/; do
  L=$(basename "$d"); case "$L" in _stage_*) continue;; esac
  ok=1
  for M in cms165 cms122; do
    f="results/delta_rt_${L}_${M}.json"
    git ls-files --error-unmatch "$f" > /dev/null 2>&1 && git diff --quiet -- "$f" || ok=0
  done
  [ "$ok" = 1 ] || { echo "keep   $L (deltas not committed)"; continue; }
  sz=$(du -sh "$d" "pkgs/v2asm/inj_$L" 2>/dev/null | awk '{print $1}' | tr '\n' ' ')
  if [ "${APPLY:-0}" = "1" ]; then rm -rf "$d" "pkgs/v2asm/inj_$L" "pkgs/v2inj/_stage_$L"; echo "removed $L ($sz)"; else echo "would remove $L ($sz)"; fi
  n=$((n + 1))
done
echo "streams eligible: $n; disk free $(python3 -c "import shutil; print(shutil.disk_usage('.').free // 10**9)") GB"
