#!/bin/bash
# Core grid runner (run plan section 5): one stream per class x severity x seed from protocol/registry-block-a.csv, seed by seed, resumable.
# preflight (2026-12-15): the message source and the clean reference must both exist before any row starts
# A stream is skipped when results/raw/run_<LABEL>.json exists. Each stream runs scripts/run_injected.sh with the registry's scope on the
# clean arm cm5; its conversion tree is removed after scoring (bundles kept until the summary is committed). Log: results/raw/core_grid.log.
# Disk: MIN_START_GB (40) and MIN_STREAM_GB (20) floors, see below.
# Holdout (after the core grid is reported; run-plan section 4): MSGSRC=hold CLEAN=hold IPP_IDS_165=results/raw/direct_ipp_ids_hold.txt \
#   IPP_IDS_122=results/raw/direct_cms122_ipp_ids_hold.txt bash scripts/run_core_grid.sh "11 12" "holdout"   (36 streams, labels h_*)
# Usage: [DRY=1] bash scripts/run_core_grid.sh [SEEDS="2 3 4"] [TIERS="core secondary control exploratory"] [WORKERS=4]   (DRY=1 prints the queue only)
#   The co-occurrence stream (CO) is produced by scripts/inject_cooccurrence.py (CS then MRG) and scored SCOPE=both per the registry.
set -uo pipefail; cd "$(dirname "$0")/.."
SEEDS="${1:-2 3 4}"; TIERS="${2:-core secondary control exploratory}"; W="${3:-4}"; LOG=results/raw/core_grid.log; touch "$LOG"
export MSGSRC="${MSGSRC:-cm3}"; CLEAN="${CLEAN:-cm5}"
if [ -d "pkgs/v2/$MSGSRC/A" ] && [ -d "pkgs/v2asm/$CLEAN/A" ]; then echo "preflight: sources ok (messages pkgs/v2/$MSGSRC/A, reference pkgs/v2asm/$CLEAN/A)"
elif [ "${DRY:-0}" = "1" ]; then echo "preflight (dry run): sources pkgs/v2/$MSGSRC/A or pkgs/v2asm/$CLEAN/A not present yet"
else echo "preflight FAILED: missing message source pkgs/v2/$MSGSRC/A or clean reference pkgs/v2asm/$CLEAN/A"; exit 2; fi
python3 - "$SEEDS" "$TIERS" <<'PY' > /tmp/grid_streams.txt
import csv, sys
seeds = [int(s) for s in sys.argv[1].split()]; tiers = sys.argv[2].split(); seen = []

for s in seeds:
    for r in csv.DictReader(open("protocol/registry-block-a.csv")):
        if int(r["seed"]) != s or r["tier"] not in tiers: continue
        key = (r["stream_label"], r["class"], r["severity_pct"], r["seed"], r["scope"])
        if key not in seen: seen.append(key)
for k in seen: print(" ".join(k))
PY
if [ "${DRY:-0}" = "1" ]; then echo "dry run: $(wc -l < /tmp/grid_streams.txt | tr -d ' ') streams in order:"; cat /tmp/grid_streams.txt; exit 0; fi
# disk preflight (2026-12-17, run plan section 4): a batch starts only with MIN_START_GB free; each stream only with MIN_STREAM_GB free.
# Below the stream floor the queue stops cleanly; it resumes where it stopped (finished streams are skipped) after scripts/grid_cleanup.sh.
free_gb() { python3 -c "import shutil; print(shutil.disk_usage('.').free // 10**9)"; }
MIN_START_GB="${MIN_START_GB:-40}"; MIN_STREAM_GB="${MIN_STREAM_GB:-20}"
F=$(free_gb); echo "preflight: disk free ${F} GB (start floor ${MIN_START_GB}, stream floor ${MIN_STREAM_GB})"
[ "$F" -ge "$MIN_START_GB" ] || { echo "preflight FAILED: ${F} GB free, below ${MIN_START_GB}; run scripts/grid_cleanup.sh first" | tee -a "$LOG"; exit 3; }
echo "=== grid start $(date '+%F %T'); streams queued: $(wc -l < /tmp/grid_streams.txt)" | tee -a "$LOG"
while read -r LABEL CLS SEV SEED SCOPE; do
  [ -z "$LABEL" ] && continue
  if [ -e "results/raw/run_${LABEL}.json" ]; then echo "skip $LABEL (done)" | tee -a "$LOG"; continue; fi
  F=$(free_gb); [ "$F" -ge "$MIN_STREAM_GB" ] || { echo "STOP before $LABEL: ${F} GB free, below ${MIN_STREAM_GB}; commit the summary, run scripts/grid_cleanup.sh, then rerun to resume" | tee -a "$LOG"; break; }
  SEVF=$(python3 -c "print(int('$SEV')/100)")
  echo "--- $LABEL $(date '+%T')" | tee -a "$LOG"
  if ! bash scripts/run_injected.sh "$LABEL" "$CLS" "$SEVF" "$SEED" "$SCOPE" "$W" "$CLEAN" 2>&1 | tee -a "$LOG" | grep -E "inject:|convert:|assemble:|TOTAL rt_${LABEL}_cms1[0-9]+:|includes 0|EXCLUDES 0|score\+compare"; then
    echo "FAILED $LABEL (first attempt); retrying once from scratch" | tee -a "$LOG"; rm -rf "pkgs/v2inj/$LABEL" "pkgs/v2conv/inj_$LABEL" "pkgs/v2asm/inj_$LABEL" "results/raw/run_${LABEL}.json"
    bash scripts/run_injected.sh "$LABEL" "$CLS" "$SEVF" "$SEED" "$SCOPE" "$W" "$CLEAN" 2>&1 | tee -a "$LOG" | grep -E "TOTAL|score\+compare" || echo "FAILED $LABEL twice: reported as a missing row" | tee -a "$LOG"
  fi
  rm -rf "pkgs/v2conv/inj_$LABEL"
done < /tmp/grid_streams.txt
echo "=== grid end $(date '+%F %T')" | tee -a "$LOG"
