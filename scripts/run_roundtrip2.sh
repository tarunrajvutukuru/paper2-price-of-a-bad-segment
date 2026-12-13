#!/bin/bash
# Round trip for one arm, two measures: generate v2 -> convert (LinuxForHealth 1.0.19, zone pinned) -> assemble per delivered identity
# (stage 0 join rule, 4b, 4c, 4d side channel) -> score CMS165 and CMS122 -> inverse check.
# Usage: bash scripts/run_roundtrip2.sh ARM SRC_DIR LABEL [LIMIT] [WORKERS]
#   env GEN_EXTRA passes extra generator flags (e.g. --no-spm for the SPM-absent structural arm)
#   ARM A|B ; SRC_DIR trimmed Synthea bundles (also the side-channel source) ; LABEL names outputs ; LIMIT first N patients (0 = all)
set -euo pipefail
cd "$(dirname "$0")/.."
ARM="$1"; SRC="$2"; LABEL="$3"; LIMIT="${4:-0}"; W="${5:-4}"; GENFLAGS="${GENFLAGS:-}"  # e.g. GENFLAGS=--no-spm for the SPM-absent structural arm
V2="pkgs/v2/$LABEL"; CONV="pkgs/v2conv/$LABEL/$ARM"; ASM="pkgs/v2asm/$LABEL/$ARM"; ST0="pkgs/v2st0/$LABEL/$ARM"
mkdir -p "$V2" "$CONV" "$ASM" "$ST0" results/raw
IDX="results/raw/synthea_index.json"; python3 scripts/build_src_index.py "$SRC" "$IDX"
T0=$(date +%s)
python3 scripts/gen_v2.py --src "$SRC" --out "$V2" --arm "$ARM" --limit "$LIMIT" $GENFLAGS ${GEN_EXTRA:-}
T1=$(date +%s); echo "generate: $((T1-T0))s"
java -jar tools/v2fhir/target/v2fhir.jar "$V2/$ARM" "$CONV" America/New_York 2>/dev/null | tail -1
T2=$(date +%s); echo "convert: $((T2-T1))s"
: > "results/raw/assemble_${LABEL}_${ARM}.jsonl"
for d in "$V2/$ARM"/*/; do
  m=$(basename "$d")
  python3 scripts/assemble_patient.py "$d" "$CONV/$m" "$ASM/$m.json" "$ST0/$m.json" "$IDX" >> "results/raw/assemble_${LABEL}_${ARM}.jsonl"
done
T3=$(date +%s); echo "assemble: $((T3-T2))s"
python3 - "results/raw/assemble_${LABEL}_${ARM}.jsonl" <<'PY'
import json, sys
rows=[json.loads(l) for l in open(sys.argv[1]) if l.strip()]
keys=["messages","converted","convert_errors","patients_in_group","patients_retired","side_channel_sources","side_channel_source_missing","rule3_applied","encounters_in","encounters_merged","bp_panels","bp_unpaired","enc_type_repaired","side_channel_added"]
print("assembly diagnostics over", len(rows), "groups:", json.dumps({k:sum(r.get(k,0) for r in rows) for k in keys}))
PY
for M in cms165 cms122; do
  python3 scripts/score_batches.py --bundle "pkgs/${M}_ecqm-fhir-update-2025.json" --patients "$ASM" --label "rt_${LABEL}_${ARM}_${M}" --batch 500 --workers "$W" | grep TOTAL
done
T4=$(date +%s); echo "score: $((T4-T3))s ; total $((T4-T0))s"
python3 scripts/invert_normalization.py "$ASM" "$ST0" | tee "evidence/invert_check_${LABEL}_${ARM}.txt" | tail -1
