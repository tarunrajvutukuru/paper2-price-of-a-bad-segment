#!/usr/bin/env bash
# Convert one arm with the second converter. Usage: bash scripts/run_convert_c2.sh SRC ARM MODE [ZONE]
#   MODE shipped: shipped templates only (structural row c2-shipped); MODE plus: shipped plus tools/c2_templates/PPR_PC1.liquid (arm c2+)
#   reads pkgs/v2/SRC/ARM (or MSG_DIR); writes pkgs/v2conv_c2/MODE/SRC/ARM (or OUT_DIR) (<patient>/<msg>.json) and r_steps.json there
set -euo pipefail
SRC="$1"; ARM="$2"; MODE="$3"; ZONE="${4:-America/New_York}"; export TZ="$ZONE"
export DOTNET_ROOT="$HOME/.dotnet"; export PATH="$HOME/.dotnet:$PATH"; export DOTNET_CLI_TELEMETRY_OPTOUT=1
CLI=tools/fhir-converter/src/Microsoft.Health.Fhir.Liquid.Converter.Tool/bin/Release/net8.0/Microsoft.Health.Fhir.Liquid.Converter.Tool.dll
MSG="${MSG_DIR:-pkgs/v2/$SRC/$ARM}"; OUT="${OUT_DIR:-pkgs/v2conv_c2/$MODE/$SRC/$ARM}"; WORK="/tmp/c2_work_${MODE}_${SRC}_${ARM}"  # MSG_DIR/OUT_DIR: injected runs (scripts/run_injected_c2.sh)
rm -rf "$WORK" "$OUT"; mkdir -p "$WORK/tpl" "$WORK/in" "$WORK/out" "$OUT"
cp -R tools/fhir-converter/data/Templates/Hl7v2/. "$WORK/tpl/"
PPR_TPL="${PPR_TPL:-tools/c2_templates/PPR_PC1.liquid}"  # override only for template probes; the pinned file is the default
[ "$MODE" = "plus" ] && { cp "$PPR_TPL" "$WORK/tpl/PPR_PC1.liquid"; echo "author template $PPR_TPL $(shasum -a 256 "$PPR_TPL" | cut -c1-16)"; }
T0=$(date +%s)
python3 - "$(cd "$MSG" && pwd)" "$WORK/in" <<'PY'
import os, sys
src, dst = sys.argv[1:3]; n = 0
for patient in os.listdir(src):
    pd = os.path.join(src, patient)
    if not os.path.isdir(pd): continue
    for f in os.listdir(pd):
        if not f.endswith(".hl7"): continue
        t = f[:-4].split("_", 1)[1].upper(); d = os.path.join(dst, t); os.makedirs(d, exist_ok=True)
        os.symlink(os.path.join(pd, f), os.path.join(d, patient + "_" + f)); n += 1
print("staged", n, "messages")
PY
for d in "$WORK"/in/*/; do
  t=$(basename "$d"); [ -f "$WORK/tpl/$t.liquid" ] || { echo "no root template $t: $(ls "$d" | wc -l | tr -d ' ') messages skipped"; continue; }
  mkdir -p "$WORK/out/$t"; dotnet "$CLI" convert -d "$WORK/tpl" -r "$t" -i "$d" -o "$WORK/out/$t" > "$WORK/$t.log" 2>&1
  echo "$t: in $(ls "$d" | wc -l | tr -d ' ') out $(ls "$WORK/out/$t" | wc -l | tr -d ' ')"
done
T1=$(date +%s); echo "convert seconds $((T1-T0))"
python3 scripts/c2_r_steps.py "$WORK/out" "$MSG" "$OUT"
echo "r_steps seconds $(( $(date +%s) - T1 ))"; echo "converted tree: $OUT"
