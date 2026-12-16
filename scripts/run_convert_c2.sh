#!/usr/bin/env bash
# Convert one arm with the second converter. Usage: bash scripts/run_convert_c2.sh SRC ARM MODE [ZONE]
#   MODE shipped: shipped templates only (structural row c2-shipped); MODE plus: shipped plus tools/c2_templates/PPR_PC1.liquid (arm c2+)
#   reads pkgs/v2/SRC/ARM; writes pkgs/v2conv_c2/MODE/SRC/ARM (<patient>/<msg>.json) and r_steps.json there
set -euo pipefail
SRC="$1"; ARM="$2"; MODE="$3"; ZONE="${4:-America/New_York}"; export TZ="$ZONE"
export DOTNET_ROOT="$HOME/.dotnet"; export PATH="$HOME/.dotnet:$PATH"; export DOTNET_CLI_TELEMETRY_OPTOUT=1
CLI=tools/fhir-converter/src/Microsoft.Health.Fhir.Liquid.Converter.Tool/bin/Release/net8.0/Microsoft.Health.Fhir.Liquid.Converter.Tool.dll
MSG="pkgs/v2/$SRC/$ARM"; OUT="pkgs/v2conv_c2/$MODE/$SRC/$ARM"; WORK="/tmp/c2_work_${MODE}_${SRC}_${ARM}"
rm -rf "$WORK" "$OUT"; mkdir -p "$WORK/tpl" "$WORK/in" "$WORK/out" "$OUT"
cp -R tools/fhir-converter/data/Templates/Hl7v2/. "$WORK/tpl/"
[ "$MODE" = "plus" ] && cp tools/c2_templates/PPR_PC1.liquid "$WORK/tpl/"
T0=$(date +%s)
find "$PWD/$MSG" -name "*.hl7" | while read -r f; do
  t=$(basename "$f" .hl7 | sed -E 's/^[0-9]+_//' | tr a-z A-Z); mkdir -p "$WORK/in/$t"
  ln -s "$f" "$WORK/in/$t/$(basename "$(dirname "$f")")_$(basename "$f")"
done
for d in "$WORK"/in/*/; do
  t=$(basename "$d"); [ -f "$WORK/tpl/$t.liquid" ] || { echo "no root template $t: $(ls "$d" | wc -l | tr -d ' ') messages skipped"; continue; }
  mkdir -p "$WORK/out/$t"; dotnet "$CLI" convert -d "$WORK/tpl" -r "$t" -i "$d" -o "$WORK/out/$t" > "$WORK/$t.log" 2>&1
  echo "$t: in $(ls "$d" | wc -l | tr -d ' ') out $(ls "$WORK/out/$t" | wc -l | tr -d ' ')"
done
T1=$(date +%s); echo "convert seconds $((T1-T0))"
python3 scripts/c2_r_steps.py "$WORK/out" "$MSG" "$OUT"
echo "r_steps seconds $(( $(date +%s) - T1 ))"; echo "converted tree: $OUT"
