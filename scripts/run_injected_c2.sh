#!/bin/bash
# One injected run on the second converter arm c2+ (PROTOCOL H5): inject (same injector, class, severity and seed as the first
# converter's grid, so the defective stream is byte-identical; the manifest sha256 is recorded) -> convert the touched folders with
# c2+ (shipped templates plus the pinned author template, R steps) -> assemble them with the unchanged receiver -> splice into the
# c2+ clean arm's bundles -> score both measures on the full population (no splice gates on the second arm) -> compare with the
# c2+ clean arm -> component deltas with bootstrap.
# Usage: bash scripts/run_injected_c2.sh LABEL CLS SEVERITY SEED [WORKERS=4] [CLEAN=c2p]
#   CLEAN: the c2+ clean reference, pkgs/v2asm/CLEAN/A and results/raw/score_rt_CLEAN_A_<M>; messages from pkgs/v2/MSGSRC/A
#   (MSGSRC defaults to cm3; mini for CLEAN=c2pmini). Classes not run on the second arm (PROTOCOL H5): CO, TZa, NEG.
#   Outputs: pkgs/v2inj/c2_LABEL, pkgs/v2conv_c2/inj/c2_LABEL, pkgs/v2asm/inj_c2_LABEL/{new,st0,run}, results/score_rt_c2_LABEL_<M>.*,
#   results/delta_rt_c2_LABEL_<M>.json, results/raw/run_c2_LABEL.json
set -euo pipefail; cd "$(dirname "$0")/.."
LABEL="$1"; CLS="$2"; SEV="$3"; SEED="$4"; W="${5:-4}"; CLEAN="${6:-c2p}"
case "$CLS" in CO|TZa|NEG) echo "run_injected_c2: class $CLS is not run on the second arm (PROTOCOL H5)" >&2; exit 2;; esac
MSGSRC="${MSGSRC:-cm3}"; [ "$CLEAN" = "c2pmini" ] && MSGSRC="mini"
[ -d "pkgs/v2/$MSGSRC/A" ] || { echo "run_injected_c2: message source pkgs/v2/$MSGSRC/A missing" >&2; exit 2; }
[ -d "pkgs/v2asm/$CLEAN/A" ] || { echo "run_injected_c2: c2+ clean reference pkgs/v2asm/$CLEAN/A missing" >&2; exit 2; }
L="c2_$LABEL"; INJ="pkgs/v2inj/$L"; CONV="pkgs/v2conv_c2/inj/$L"; ASM="pkgs/v2asm/inj_$L"; IDX="results/raw/synthea_index.json"
echo "c2+ injected run $L: $CLS $SEV seed $SEED; messages pkgs/v2/$MSGSRC/A; clean reference $CLEAN; HEAD $(git rev-parse --short HEAD)"
echo "author template $(shasum -a 256 tools/c2_templates/PPR_PC1.liquid | cut -c1-16)"
T0=$(date +%s); rm -rf "$INJ" "$CONV" "$ASM" "pkgs/v2inj/_stage_$L"; mkdir -p "$CONV" "$ASM/new" "$ASM/st0" "$ASM/run" results/raw
python3 scripts/inject.py --src "pkgs/v2/$MSGSRC/A" --out "$INJ" --cls "$CLS" --severity "$SEV" --seed "$SEED" > "results/raw/inject_$L.json"
ZONE=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone'])"); TOUCHED=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['touched_count'])")
MSHA=$(shasum -a 256 "$INJ/manifest.csv" | cut -c1-64)
T1=$(date +%s); echo "inject: $((T1-T0))s; touched folders $TOUCHED; zone $ZONE; manifest sha256 $MSHA"
if [ "$CLS" = "TZb" ]; then  # graded receiver zone: sampled messages converted under the wrong zone, the rest under the right one
  ZR=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone_right'])"); ST="pkgs/v2inj/_stage_$L"; mkdir -p "$ST/wrong" "$ST/right"
  python3 - "$INJ" "$ST" <<'PY'
import sys,os,glob; inj,st=sys.argv[1:3]; wrong=set(open(os.path.join(inj,"zone_wrong.txt")).read().split())
for f in glob.glob(os.path.join(inj,"*","*.hl7")):
    rel=os.path.relpath(f,inj); dest=os.path.join(st,"wrong" if rel in wrong else "right",rel); os.makedirs(os.path.dirname(dest),exist_ok=True); os.symlink(os.path.abspath(f),dest)
print("staged:",len(wrong),"wrong-zone files;",len(glob.glob(os.path.join(st,"right","*","*.hl7"))),"right-zone files")
PY
  for side in wrong right; do
    Z=$([ "$side" = wrong ] && echo "$ZONE" || echo "$ZR")
    MSG_DIR="$ST/$side" OUT_DIR="$CONV.$side" bash scripts/run_convert_c2.sh inj "${L}_$side" plus "$Z" | grep -E "^(ADT|ORU|PPR|no root|convert sec)" | sed "s/^/  $side /"
    cp -R "$CONV.$side/." "$CONV/"; mv "$CONV/r_steps.json" "$CONV/r_steps_$side.json"; rm -rf "$CONV.$side"
  done
else
  MSG_DIR="$INJ" OUT_DIR="$CONV" bash scripts/run_convert_c2.sh inj "$L" plus "$ZONE" | grep -E "^(ADT|ORU|PPR|no root|convert sec)"
fi
T2=$(date +%s); echo "convert + R steps: $((T2-T1))s"
: > "results/raw/assemble_$L.jsonl"
for d in $(python3 -c "import json;print(' '.join(json.load(open('$INJ/run.json'))['touched_folders']))"); do
  [ -d "$INJ/$d" ] || continue   # an absorbed patient's folder no longer exists in the defective stream
  python3 scripts/assemble_patient.py "$INJ/$d" "$CONV/$d" "$ASM/new/$d.json" "$ASM/st0/$d.json" "$IDX" >> "results/raw/assemble_$L.jsonl"
done
T3=$(date +%s); echo "assemble: $((T3-T2))s; new bundles $(ls "$ASM/new" | wc -l | tr -d ' ')"
python3 - "$INJ/run.json" "pkgs/v2asm/$CLEAN/A" "$ASM/new" "$ASM/run" <<'PY'
import json,sys,os,glob
touched=set(json.load(open(sys.argv[1]))["touched_folders"]); clean,new,run=sys.argv[2:5]; n=0
for f in glob.glob(os.path.join(clean,"*.json")):
    if os.path.basename(f)[:-5] not in touched: os.symlink(os.path.abspath(f), os.path.join(run,os.path.basename(f))); n+=1
m=0
for f in glob.glob(os.path.join(new,"*.json")): os.symlink(os.path.abspath(f), os.path.join(run,os.path.basename(f))); m+=1
print(f"splice: {n} clean + {m} new = {n+m} bundles")
PY
for M in cms165 cms122; do
  REF="rt_${CLEAN}_A_${M}"; LAB="rt_${L}_${M}"
  python3 scripts/score_batches.py --bundle "pkgs/${M}_ecqm-fhir-update-2025.json" --patients "$ASM/run" --label "$LAB" --batch 500 --workers "$W" | grep -E "TOTAL|NO_RECORD"
  python3 scripts/compare_arms.py "$REF" "$LAB" --map-dir "$ASM/run" | grep -E "^\| " | grep -v "^| class\|^| ---" | sed "s/^/  $M /"
  python3 scripts/bootstrap_components.py "$REF" "$LAB" 2000 20261208 --manifest "$INJ/manifest.csv" | sed "s/^/  $M /"
done
T4=$(date +%s); echo "score+compare: $((T4-T3))s; total $((T4-T0))s"
python3 - "$L" "$CLS" "$SEV" "$SEED" "$CLEAN" "$INJ/run.json" "$MSHA" $((T1-T0)) $((T2-T1)) $((T3-T2)) $((T4-T3)) <<'PY'
import json,sys; a=sys.argv[1:]; r=json.load(open(a[5]))
json.dump({"label":a[0],"arm":"c2+","cls":a[1],"severity":float(a[2]),"seed":int(a[3]),"clean":a[4],"zone":r["zone"],"units":r["units"],"touched_count":r["touched_count"],
           "manifest_rows":r["manifest_rows"],"manifest_sha256":a[6],"seconds":{"inject":int(a[7]),"convert_r_steps":int(a[8]),"assemble":int(a[9]),"score_compare":int(a[10])}},
          open(f"results/raw/run_{a[0]}.json","w"), indent=1)
PY
