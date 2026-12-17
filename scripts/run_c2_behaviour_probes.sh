#!/bin/bash
# The five behaviour probes repeated on the second converter (PROTOCOL H5 order of work, item 1): PV1-4 system, PRB category and status,
# PR1 status, Observation category with and without SPM-4, A40 handling. Each probe set is converted by the first converter (as committed),
# by the second converter raw (shipped templates plus the pinned author template, before R steps) and by c2+ (after R steps).
# Probe files are staged for the second converter under names taken from their own MSH-9 (its runner picks the root template from the
# file name); the map from original to staged name is printed. Usage: bash scripts/run_c2_behaviour_probes.sh   (writes evidence/c2_behaviour_probes_<date>.md)
set -uo pipefail; cd "$(dirname "$0")/.."
OUT="evidence/c2_behaviour_probes_$(date +%F).md"; ZONE=America/New_York; J=tools/v2fhir/target/v2fhir.jar
echo "# Behaviour probes on the second converter ($(date +%F), HEAD $(git rev-parse --short HEAD), author template $(shasum -a 256 tools/c2_templates/PPR_PC1.liquid | cut -c1-16))" > "$OUT"
for S in tests/v2_probe_pv14 tests/v2_probe_session10 tests/v2_probe_converter tests/v2_probe_prb_branches tests/v2_probe_spm4 tests/v2_probe_a40; do
  n=$(basename "$S"); ST="/tmp/c2bp_stage/$n"; rm -rf "$ST" "/tmp/c2bp_c1/$n" "/tmp/c2bp_c2p/$n"; mkdir -p "$ST"
  echo "" >> "$OUT"; echo "## $n" >> "$OUT"; echo '```' >> "$OUT"
  python3 - "$S" "$ST" >> "$OUT" <<'PY'
import os, sys
src, st = sys.argv[1:3]; i = 0
for root, _, files in sorted(os.walk(src)):
    for f in sorted(files):
        if not f.endswith(".hl7"): continue
        p = os.path.join(root, f); msh = open(p, newline="").read().replace("\n", "\r").split("\r")[0].split("|")
        typ, trig = (msh[8].split("^") + [""])[:2]
        folder = os.path.relpath(root, src).replace(os.sep, "__"); folder = "P0" if folder == "." else folder
        os.makedirs(os.path.join(st, folder), exist_ok=True); name = f"{i:04d}_{typ.lower()}_{trig}.hl7"; i += 1
        os.symlink(os.path.abspath(p), os.path.join(st, folder, name)); print(f"staged {os.path.relpath(p, src)} -> {folder}/{name}")
PY
  echo "--- first converter" >> "$OUT"
  java -jar "$J" "$S" "/tmp/c2bp_c1/$n" "$ZONE" 2>/dev/null | tail -1 >> "$OUT"
  python3 scripts/inspect_behaviour.py "/tmp/c2bp_c1/$n" >> "$OUT"
  MSG_DIR="$ST" OUT_DIR="/tmp/c2bp_c2p/$n" bash scripts/run_convert_c2.sh bp "$n" plus "$ZONE" | grep -E "^(no root|[A-Z]+_[A-Z0-9]+: in)" >> "$OUT"
  echo "--- second converter raw (before R steps)" >> "$OUT"
  python3 scripts/inspect_behaviour.py "/tmp/c2_work_plus_bp_$n/out" >> "$OUT"
  echo "--- c2+ (after R steps)" >> "$OUT"
  python3 scripts/inspect_behaviour.py "/tmp/c2bp_c2p/$n" >> "$OUT"
  echo '```' >> "$OUT"; echo "$n done"
done
echo "written $OUT ($(wc -l < "$OUT" | tr -d ' ') lines)"
