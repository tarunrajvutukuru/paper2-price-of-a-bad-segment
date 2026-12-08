#!/bin/bash
# Generate the Paper 2 study population with every parameter fixed. Declared before generation.
# Usage: bash scripts/gen_population.sh            (20,000 patients, seed 20261207)
#        bash scripts/gen_population.sh 200 999     (small smoke run: population, seed)
set -euo pipefail
cd "$(dirname "$0")/.."
POP="${1:-20000}"
SEED="${2:-20261207}"
JAR="pkgs/synthea/synthea-with-dependencies.jar"
OUT="pkgs/synthea/pop${POP}_s${SEED}"
LOG="pkgs/synthea/gen_pop${POP}_s${SEED}.log"
if [ ! -f "$JAR" ]; then
  SRC="$HOME/Desktop/JMIR Publication Material/FHIR Benchmark/benchmark/synthea"
  mkdir -p pkgs/synthea
  cp "$SRC/build/libs/synthea-with-dependencies.jar" "$JAR"
  COMMIT=$(head -1 "$SRC/SYNTHEA_COMMIT.txt")
  SHA=$(shasum -a 256 "$JAR" | cut -d' ' -f1)
  {
    echo "Synthea pin recorded $(date +%Y-%m-%d)"
    echo "source: synthetichealth/synthea commit $COMMIT, built from source for Paper 1 on 2026-11-16; jar copied unchanged"
    echo "jar: $JAR sha256 $SHA"
    echo "java: $(java -version 2>&1 | head -1)"
    echo "rationale: 3-year history keeps active chronic conditions with older onsets (verified on 300 Paper 1 patients: hypertension onsets back to 1968); reference date fixed at 2026-12-31 so regeneration is identical; Virginia as in Paper 1; FHIR only."
  } > "evidence/synthea_pin_$(date +%Y-%m-%d).txt"
fi
CMD=(java -jar "$JAR" -p "$POP" -s "$SEED" -cs "$SEED" -r 20261231
  --exporter.baseDirectory "$OUT"
  --exporter.fhir.export true
  --exporter.csv.export false
  --exporter.hospital.fhir.export false
  --exporter.practitioner.fhir.export false
  --exporter.years_of_history 3
  Virginia)
echo "command: ${CMD[*]}" | tee -a "evidence/synthea_pin_$(date +%Y-%m-%d).txt"
echo "started: $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "evidence/synthea_pin_$(date +%Y-%m-%d).txt"
nohup "${CMD[@]}" > "$LOG" 2>&1 &
echo "synthea pid $! ; log $LOG ; output $OUT"
