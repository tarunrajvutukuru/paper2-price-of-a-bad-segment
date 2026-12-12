#!/bin/bash
# Stage 4d join-rule proofs: convert the four fixture folders, assemble under the join rule with the side channel, score CMS165,
# print per-group diagnostics and per-patient populations. Usage: bash scripts/run_join_proofs.sh  (fixtures from scripts/make_join_proofs.py)
set -euo pipefail
cd "$(dirname "$0")/.."
V2=tests/join_proofs/v2; CONV=tests/join_proofs/conv; ASM=tests/join_proofs/asm; ST0=tests/join_proofs/st0
rm -rf "$CONV" "$ASM" "$ST0"; mkdir -p "$CONV" "$ASM" "$ST0"
java -jar tools/v2fhir/target/v2fhir.jar "$V2" "$CONV" America/New_York 2>/dev/null | tail -1
IDX=results/raw/synthea_index.json
for c in 1_clean 2_dob_missing 3_merge 4_split; do
  mkdir -p "$ASM/$c" "$ST0/$c"
  echo "== $c"
  python3 scripts/assemble_patient.py "$V2/$c" "$CONV/$c" "$ASM/$c/x.json" "$ST0/$c/x.json" "$IDX" | python3 -c '
import sys,json
for l in sys.stdin:
    d=json.loads(l); print(json.dumps({k:d.get(k) for k in ("primary","identifiers","patients_in_group","patients_retired","side_channel_sources","side_channel_source_missing","side_channel_added","side_channel_by_type","encounters_in","bp_panels")}))'
  ls "$ASM/$c"
  python3 scripts/score_batches.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --patients "$ASM/$c" --label "jp_$c" --batch 10 --workers 1 | grep TOTAL
  python3 -c "import json; print(json.dumps(json.load(open('results/raw/score_jp_$c/per_patient.json'))))"
done
