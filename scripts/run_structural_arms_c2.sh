#!/bin/bash
# The three structural rows as clean streams on the second converter arm c2+ (PROTOCOL H5 order of work, item 2), beside the first
# converter's rows of 2026-12-13 (evidence/structural_arms_2026-12-13.md). Same generator, receiver and engine; conversion by c2+
# (shipped templates plus the pinned author template, R steps).
# 1. arm B-c2: PV1-4 without a code system (generator --arm B).                                          label c2sB  (messages pkgs/v2/sB)
# 2. SPM-absent-c2: lab ORU without SPM (generator --no-spm).                                             label c2sSPM (messages pkgs/v2/sSPM)
# 3. native chronic-diagnosis-c2: the c2+ clean conversion re-assembled with rule 3 skipped (NO_RULE3=1). label c2nat
# Predictions (written 2026-12-17, before the run, from the behaviour probes): arm B-c2 IPP 0 on both measures (as the first converter);
# SPM-absent-c2: CMS165 identical to the clean arm, CMS122 numerator gains through route 3 as the first converter (no laboratory
# category without SPM-4, R7 not applied); native-c2: CMS122 IPP 0, CMS165 unchanged.
# Usage: bash scripts/run_structural_arms_c2.sh   (about 4 to 4.5 hours; log results/raw/run_structural_arms_c2.log)
set -uo pipefail; cd "$(dirname "$0")/.."
SYN=pkgs/synthea/trim_all; IDX=results/raw/synthea_index.json
cmp() {  # LABEL ARM: per-patient classes against the direct scoring, both measures
  for M in cms165 cms122; do
    python3 scripts/compare_arms.py "direct_${M}_all" "rt_$1_$2_${M}" --map-dir "pkgs/v2asm/$1/$2" 2>/dev/null | grep -A8 "| class" | sed "s/^/$1 $M: /"
  done
}
{
echo "start $(date -u +%FT%TZ); HEAD $(git rev-parse --short HEAD); author template $(shasum -a 256 tools/c2_templates/PPR_PC1.liquid | cut -c1-16)"
rm -rf /tmp/c2_work_*
for row in "sB B --arm-B" "sSPM A --no-spm"; do
  set -- $row; L=$1; AR=$2; F=$3
  echo "===== $L"; T0=$(date +%s); rm -rf "pkgs/v2/$L"
  if [ "$F" = "--arm-B" ]; then python3 scripts/gen_v2.py --src "$SYN" --out "pkgs/v2/$L" --arm B --limit 0
  else python3 scripts/gen_v2.py --src "$SYN" --out "pkgs/v2/$L" --arm A --limit 0 --no-spm; fi
  echo "generate: $(( $(date +%s) - T0 ))s; messages $(find "pkgs/v2/$L/$AR" -name '*.hl7' | wc -l | tr -d ' ')"
  bash scripts/run_convert_c2.sh "$L" "$AR" plus | grep -E "^(ADT|ORU|PPR|no root|convert sec|r_steps sec|\{)"
  rm -rf "/tmp/c2_work_plus_${L}_${AR}"
  CONV="pkgs/v2conv_c2/plus/$L/$AR" bash scripts/run_assemble_score.sh "$L" "$AR" "c2$L" 4 "$SYN" 2>&1 | grep -E "TOTAL|NO_RECORD|RESULT|inverse|rule3"
  cmp "c2$L" "$AR"
  [ "$L" = "sSPM" ] && python3 scripts/cms122_routes.py "rt_c2sSPM_A_cms122" pkgs/v2asm/c2sSPM/A pkgs/cms122_ecqm-fhir-update-2025.json --workers 4 2>&1 | grep -E "^\| " | sed "s/^/c2sSPM routes: /"
  echo "$L total: $(( $(date +%s) - T0 ))s"
done
echo "===== native chronic-diagnosis (rule 3 skipped), from the c2+ clean conversion"; T0=$(date +%s)
NO_RULE3=1 CONV=pkgs/v2conv_c2/plus/cm3/A bash scripts/run_assemble_score.sh cm3 A c2nat 4 "$SYN" 2>&1 | grep -E "TOTAL|NO_RECORD|RESULT|inverse"
grep -o '"rule3_applied": [0-9]*' results/raw/assemble_c2nat_A.jsonl | awk '{s+=$2} END {print "rule3_applied total:", s}'
cmp c2nat A
echo "native total: $(( $(date +%s) - T0 ))s"
echo "end $(date -u +%FT%TZ)"
} 2>&1 | tee results/raw/run_structural_arms_c2.log
