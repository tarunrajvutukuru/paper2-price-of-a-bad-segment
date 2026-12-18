#!/bin/bash
# H5 queue (PROTOCOL.md second converter arm; registry tiers secondary-c2+ and structural-c2+): the 18 c2+ streams (six classes at 20% on
# seeds 2, 3, 4), each through scripts/run_injected_c2.sh against the c2+ clean arm c2p, seed by seed, resumable; runs after the holdout.
# A stream is skipped when results/raw/run_<stream_label>.json exists; its conversion tree is removed after scoring; disk floors as the
# core grid. H5 is reported in full once all 18 streams have run; a stream that fails twice is logged as a technical failure at the time.
# Usage: [DRY=1] bash scripts/run_h5_grid.sh [WORKERS=4]   (log results/raw/h5_grid.log)
set -uo pipefail; cd "$(dirname "$0")/.."
W="${1:-4}"; LOG=results/raw/h5_grid.log; touch "$LOG"
[ -d pkgs/v2/cm3/A ] && [ -d pkgs/v2asm/c2p/A ] && echo "preflight: sources ok (messages pkgs/v2/cm3/A, c2+ reference pkgs/v2asm/c2p/A)" || { echo "preflight FAILED: missing pkgs/v2/cm3/A or pkgs/v2asm/c2p/A" | tee -a "$LOG"; exit 2; }
python3 - <<'PY' > /tmp/h5_streams.txt
import csv; seen = []
for s in (2, 3, 4):
    for r in csv.DictReader(open("protocol/registry-block-a.csv")):
        if r["tier"] in ("secondary-c2+", "structural-c2+") and int(r["seed"]) == s:
            k = (r["stream_label"], r["class"], r["severity_pct"], r["seed"])
            if k not in seen: seen.append(k)
for k in seen: print(" ".join(k))
PY
if [ "${DRY:-0}" = "1" ]; then echo "dry run: $(wc -l < /tmp/h5_streams.txt | tr -d ' ') streams in order:"; cat /tmp/h5_streams.txt; exit 0; fi
free_gb() { python3 -c "import shutil; print(shutil.disk_usage('.').free // 10**9)"; }
MIN_START_GB="${MIN_START_GB:-40}"; MIN_STREAM_GB="${MIN_STREAM_GB:-20}"; F=$(free_gb)
[ "$F" -ge "$MIN_START_GB" ] || { echo "preflight FAILED: ${F} GB free, below ${MIN_START_GB}" | tee -a "$LOG"; exit 3; }
echo "=== H5 start $(date '+%F %T'); streams queued: $(wc -l < /tmp/h5_streams.txt)" | tee -a "$LOG"
while read -r SL CLS SEV SEED; do
  [ -z "$SL" ] && continue; L="${SL#c2_}"
  if [ -e "results/raw/run_${SL}.json" ]; then echo "skip $SL (done)" | tee -a "$LOG"; continue; fi
  F=$(free_gb); [ "$F" -ge "$MIN_STREAM_GB" ] || { echo "STOP before $SL: ${F} GB free; commit, run scripts/grid_cleanup.sh, rerun to resume" | tee -a "$LOG"; break; }
  SEVF=$(python3 -c "print(int('$SEV')/100)"); echo "--- $SL $(date '+%T')" | tee -a "$LOG"
  if ! bash scripts/run_injected_c2.sh "$L" "$CLS" "$SEVF" "$SEED" "$W" c2p 2>&1 | tee -a "$LOG" | grep -E "inject:|convert|assemble:|TOTAL|score\+compare"; then
    echo "FAILED $SL (first attempt); retrying once" | tee -a "$LOG"
    bash scripts/run_injected_c2.sh "$L" "$CLS" "$SEVF" "$SEED" "$W" c2p 2>&1 | tee -a "$LOG" | grep -E "TOTAL|score\+compare" || echo "FAILED $SL twice: technical failure, logged" | tee -a "$LOG"
  fi
  rm -rf "pkgs/v2conv_c2/inj/$SL"
done < /tmp/h5_streams.txt
echo "=== H5 end $(date '+%F %T')" | tee -a "$LOG"
