#!/bin/bash
# Check of the graded TZb conversion (stage 5): stage a TZb injection into wrong/right trees, convert each under its zone into one output tree,
# and report the UTC offsets found in the converted Observation/Encounter timestamps of sampled vs unsampled messages.
# Usage: bash scripts/check_tzb_stage.sh INJ_DIR CONV_DIR     (INJ_DIR from scripts/inject.py --cls TZb)
set -euo pipefail; cd "$(dirname "$0")/.."; INJ="$1"; CONV="$2"; ST="${CONV}_stage"; rm -rf "$ST" "$CONV"; mkdir -p "$ST/wrong" "$ST/right" "$CONV"
ZW=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone'])"); ZR=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone_right'])")
python3 - "$INJ" "$ST" <<'PY'
import sys,os,glob; inj,st=sys.argv[1:3]; wrong=set(open(os.path.join(inj,"zone_wrong.txt")).read().split())
for f in glob.glob(os.path.join(inj,"*","*.hl7")):
    rel=os.path.relpath(f,inj); dest=os.path.join(st,"wrong" if rel in wrong else "right",rel); os.makedirs(os.path.dirname(dest),exist_ok=True); os.symlink(os.path.abspath(f),dest)
print("staged:",len(wrong),"wrong-zone files;",len(glob.glob(os.path.join(st,"right","*","*.hl7"))),"right-zone files")
PY
java -jar tools/v2fhir/target/v2fhir.jar "$ST/wrong" "$CONV" "$ZW" 2>/dev/null | tail -1
java -jar tools/v2fhir/target/v2fhir.jar "$ST/right" "$CONV" "$ZR" 2>/dev/null | tail -1
python3 - "$INJ" "$CONV" <<'PY'
import sys,os,re,glob,collections; inj,conv=sys.argv[1:3]; wrong=set(open(os.path.join(inj,"zone_wrong.txt")).read().split())
off=collections.Counter(); n=collections.Counter()
for f in glob.glob(os.path.join(conv,"*","*.json")):
    rel=os.path.relpath(f,conv)[:-5]+".hl7"; grp="sampled" if rel in wrong else "unsampled"; n[grp]+=1
    for m in set(re.findall(r'"(?:effectiveDateTime|start|end)": "\d{4}-\d\d-\d\dT[\d:.]+([+-]\d\d:\d\d)"', open(f).read())): off[(grp,m)]+=1
print("converted files:", dict(n)); print("files by (group, offset):", {f"{g} {o}": c for (g,o),c in sorted(off.items())})
print("RESULT:", "PASS" if all(o in ("-08:00","-07:00") for (g,o) in off if g=="sampled") and all(o in ("-05:00","-04:00") for (g,o) in off if g=="unsampled") else "FAIL")
PY
