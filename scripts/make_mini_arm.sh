#!/bin/bash
# Build a 30-folder "mini" clean arm from cm3 (messages, converted resources, assembled bundles) for apparatus tests that need Java.
# Usage: bash scripts/make_mini_arm.sh [N=30] [CLEAN=cm3]   -> pkgs/v2/mini/A, pkgs/v2conv/mini/A, pkgs/v2asm/mini/A, pkgs/v2st0/mini/A
set -euo pipefail; cd "$(dirname "$0")/.."; N="${1:-30}"; CLEAN="${2:-cm3}"; IDX="results/raw/synthea_index.json"
rm -rf pkgs/v2/mini pkgs/v2conv/mini pkgs/v2asm/mini pkgs/v2st0/mini; mkdir -p pkgs/v2/mini/A pkgs/v2conv/mini/A pkgs/v2asm/mini/A pkgs/v2st0/mini/A
for d in $(ls "pkgs/v2/$CLEAN/A" | head -n "$N"); do cp -r "pkgs/v2/$CLEAN/A/$d" pkgs/v2/mini/A/; done
java -jar tools/v2fhir/target/v2fhir.jar pkgs/v2/mini/A pkgs/v2conv/mini/A America/New_York 2>/dev/null | tail -1
for d in $(ls pkgs/v2/mini/A); do python3 scripts/assemble_patient.py "pkgs/v2/mini/A/$d" "pkgs/v2conv/mini/A/$d" "pkgs/v2asm/mini/A/$d.json" "pkgs/v2st0/mini/A/$d.json" "$IDX" > /dev/null; done
echo "mini arm: $(ls pkgs/v2/mini/A | wc -l | tr -d ' ') folders, $(ls pkgs/v2asm/mini/A | wc -l | tr -d ' ') bundles"
