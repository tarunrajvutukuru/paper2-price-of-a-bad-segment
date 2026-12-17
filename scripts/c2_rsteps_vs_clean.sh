#!/bin/bash
# R-step counts of a c2+ injected run beside the counts for the clean versions of the same touched folders.
# Usage: bash scripts/c2_rsteps_vs_clean.sh LABEL [MSGSRC=cm3]   (LABEL as given to run_injected_c2.sh, without the c2_ prefix)
set -euo pipefail; cd "$(dirname "$0")/.."
L="c2_$1"; MSGSRC="${2:-cm3}"; INJ="pkgs/v2inj/$L"; T="/tmp/c2_clean_touched_$L"
rm -rf "$T"; mkdir -p "$T"
for d in $(python3 -c "import json;print(' '.join(json.load(open('$INJ/run.json'))['touched_folders']))"); do
  [ -d "pkgs/v2/$MSGSRC/A/$d" ] && ln -s "$PWD/pkgs/v2/$MSGSRC/A/$d" "$T/$d"
done
ZONE=$(python3 -c "import json;print(json.load(open('$INJ/run.json')).get('zone_right') or json.load(open('$INJ/run.json'))['zone'])")
MSG_DIR="$T" OUT_DIR="$T.conv" bash scripts/run_convert_c2.sh inj "${L}_cleanref" plus "$ZONE" > /dev/null
python3 - "pkgs/v2conv_c2/inj/$L" "$T.conv/r_steps.json" <<'PY'
import json, sys, glob, os, collections
inj = collections.Counter()
for f in glob.glob(os.path.join(sys.argv[1], "r_steps*.json")): inj.update(json.load(open(f)))
cl = json.load(open(sys.argv[2]))
print("| R-step count | clean, same folders | injected | equal |"); print("|---|---|---|---|")
for k in sorted(set(inj) | set(cl)): print(f"| {k} | {cl.get(k, 0)} | {inj.get(k, 0)} | {'yes' if cl.get(k, 0) == inj.get(k, 0) else 'NO'} |")
PY
rm -rf "$T" "$T.conv"
