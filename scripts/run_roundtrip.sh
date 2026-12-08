#!/bin/bash
# Round trip for one arm: generate v2 -> convert (LinuxForHealth 1.0.19, zone pinned) -> assemble per patient (stage 0, 4b, 4c) -> score CMS165.
# Usage: bash scripts/run_roundtrip.sh ARM SRC_DIR LABEL [LIMIT] [WORKERS]
#   ARM A|B ; SRC_DIR trimmed Synthea bundles ; LABEL names outputs ; LIMIT first N patients (0 = all)
set -euo pipefail
cd "$(dirname "$0")/.."
ARM="$1"; SRC="$2"; LABEL="$3"; LIMIT="${4:-0}"; W="${5:-4}"
V2="pkgs/v2/$LABEL"; CONV="pkgs/v2conv/$LABEL/$ARM"; ASM="pkgs/v2asm/$LABEL/$ARM"
mkdir -p "$V2" "$CONV" "$ASM" results/raw
T0=$(date +%s)
python3 scripts/gen_v2.py --src "$SRC" --out "$V2" --arm "$ARM" --limit "$LIMIT"
T1=$(date +%s); echo "generate: $((T1-T0))s"
java -jar tools/v2fhir/target/v2fhir.jar "$V2/$ARM" "$CONV" America/New_York 2>/dev/null | tail -1
T2=$(date +%s); echo "convert: $((T2-T1))s"
: > "results/raw/assemble_${LABEL}_${ARM}.jsonl"
for d in "$V2/$ARM"/*/; do
  m=$(basename "$d")
  python3 scripts/assemble_patient.py "$d" "$CONV/$m" "$ASM/$m.json" >> "results/raw/assemble_${LABEL}_${ARM}.jsonl"
done
T3=$(date +%s); echo "assemble: $((T3-T2))s"
python3 - "results/raw/assemble_${LABEL}_${ARM}.jsonl" <<'PY'
import json, sys
rows=[json.loads(l) for l in open(sys.argv[1]) if l.strip()]
keys=["messages","converted","convert_errors","dropped_identity","encounters_in","encounters_merged","bp_panels","bp_unpaired","enc_type_repaired"]
tot={k:sum(r[k] for r in rows) for k in keys}
print("assembly diagnostics over", len(rows), "patients:", json.dumps(tot))
PY
python3 scripts/score_batches.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --patients "$ASM" --label "rt_${LABEL}_${ARM}" --batch 500 --workers "$W"
T4=$(date +%s); echo "score: $((T4-T3))s ; total $((T4-T0))s"
