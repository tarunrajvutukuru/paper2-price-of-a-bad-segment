#!/bin/bash
# Validate a directory of assembled bundles with the HL7 FHIR validator at one of three profile levels (H4).
# Usage: bash scripts/run_validator.sh LEVEL IN_DIR OUT_JSON   LEVEL = r4 | uscore | qicore
#   r4:     base FHIR R4 4.0.1 only (no IG loaded; profile tags unknown to the validator)
#   uscore: -ig hl7.fhir.us.core#6.1.0 (the version QI-Core 6.0.0 depends on; stamped 2026-12-13)
#   qicore: -ig hl7.fhir.us.qicore#6.0.0 (which pulls US Core 6.1.0)
# The validator checks each resource against the profiles declared in meta.profile (stage 4c tags) when the IG is loaded.
set -euo pipefail; cd "$(dirname "$0")/.."; LEVEL="$1"; IN="$2"; OUT="$3"; JAR=tools/validator/validator_cli.jar
case "$LEVEL" in
  r4) IG=() ;;
  uscore) IG=(-ig hl7.fhir.us.core#6.1.0) ;;
  qicore) IG=(-ig hl7.fhir.us.qicore#6.0.0) ;;
  *) echo "LEVEL must be r4, uscore or qicore"; exit 2 ;;
esac
mkdir -p "$(dirname "$OUT")"; T0=$(date +%s)
java -Xmx6g -jar "$JAR" "$IN" -version 4.0.1 ${IG[@]+"${IG[@]}"} -output "$OUT" -tx n/a > "${OUT%.json}.log" 2>&1 || true
echo "validator $LEVEL on $IN: $(( $(date +%s) - T0 ))s; output $OUT; log ${OUT%.json}.log"
