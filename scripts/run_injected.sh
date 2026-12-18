#!/bin/bash
# One injected run (stage 5/6): inject -> convert the touched folders -> assemble them (join rule, rules 1 to 3, side channel) -> splice into the
# clean arm's bundles (symlinks for untouched patients) -> score both measures -> compare with the clean arm -> component deltas with bootstrap.
# Usage: bash scripts/run_injected.sh LABEL CLS SEVERITY SEED [SCOPE=full|ipp|touched|both] [WORKERS=4] [CLEAN=cm5]
#   SCOPE=ipp scores only the clean arm's IPP patients per measure (allowed for OBX-field classes only: NV, CS; spec section 7).
#   SCOPE=touched scores the touched closure only and splices the clean arm's per-patient results (scripts/splice_scores.py); allowed for a class
#   once SCOPE=both (full scoring and spliced scoring of the same row, exact per-patient comparison, scripts/check_splice.py) has passed for it.
#   Outputs: pkgs/v2inj/LABEL (stream + manifest), pkgs/v2conv/inj_LABEL, pkgs/v2asm/inj_LABEL/{new,run,run_cms165,run_cms122},
#   results/score_rt_LABEL_<M>.*, results/compare_rt_<CLEAN>_A_<M>_vs_rt_LABEL_<M>.md, results/delta_rt_LABEL_<M>.json, results/raw/run_LABEL.json
set -euo pipefail; cd "$(dirname "$0")/.."
LABEL="$1"; CLS="$2"; SEV="$3"; SEED="$4"; SCOPE="${5:-full}"; W="${6:-4}"; CLEAN="${7:-cm5}"
# CLEAN names the reference scoring (pkgs/v2asm/CLEAN/A, results/score_rt_CLEAN_A_*); MSGSRC names the message folder the clean arm was built from
MSGSRC="${MSGSRC:-cm3}"; [ "$CLEAN" = "mini" ] && MSGSRC="${MSGSRC_MINI:-mini}"
[ -d "pkgs/v2/$MSGSRC/A" ] || { echo "run_injected: message source pkgs/v2/$MSGSRC/A missing" >&2; exit 2; }
[ -d "pkgs/v2asm/$CLEAN/A" ] || { echo "run_injected: clean reference pkgs/v2asm/$CLEAN/A missing" >&2; exit 2; }
INJ="pkgs/v2inj/$LABEL"; CONV="pkgs/v2conv/inj_$LABEL"; ASM="pkgs/v2asm/inj_$LABEL"; IDX="results/raw/synthea_index.json"
if [ "$SCOPE" = "ipp" ] && [ "$CLS" != "NV" ] && [ "$CLS" != "CS" ]; then echo "SCOPE=ipp only for NV and CS (spec section 7)"; exit 2; fi
T0=$(date +%s); rm -rf "$INJ" "$CONV" "$ASM"; mkdir -p "$CONV" "$ASM/new" "$ASM/st0" results/raw
if [ "$CLS" = "CO" ]; then python3 scripts/inject_cooccurrence.py --src "pkgs/v2/$MSGSRC/A" --out "$INJ" --severity "$SEV" --seed "$SEED" > "results/raw/inject_$LABEL.json"
else python3 scripts/inject.py --src "pkgs/v2/$MSGSRC/A" --out "$INJ" --cls "$CLS" --severity "$SEV" --seed "$SEED" > "results/raw/inject_$LABEL.json"; fi
ZONE=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone'])"); TOUCHED=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['touched_count'])")
T1=$(date +%s); echo "inject: $((T1-T0))s; touched folders $TOUCHED; zone $ZONE"
if [ "$CLS" = "TZb" ]; then  # graded receiver zone: sampled messages (zone_wrong.txt) converted under the wrong zone, the rest of the touched folders under the right one
  ZR=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone_right'])"); ST="pkgs/v2inj/_stage_$LABEL"; rm -rf "$ST"; mkdir -p "$ST/wrong" "$ST/right"
  python3 - "$INJ" "$ST" <<'PY'
import sys,os,glob; inj,st=sys.argv[1:3]; wrong=set(open(os.path.join(inj,"zone_wrong.txt")).read().split())
for f in glob.glob(os.path.join(inj,"*","*.hl7")):
    rel=os.path.relpath(f,inj); dest=os.path.join(st,"wrong" if rel in wrong else "right",rel); os.makedirs(os.path.dirname(dest),exist_ok=True); os.symlink(os.path.abspath(f),dest)
print("staged:",len(wrong),"wrong-zone files;",len(glob.glob(os.path.join(st,"right","*","*.hl7"))),"right-zone files")
PY
  java -jar tools/v2fhir/target/v2fhir.jar "$ST/wrong" "$CONV" "$ZONE" 2>/dev/null | tail -1
  java -jar tools/v2fhir/target/v2fhir.jar "$ST/right" "$CONV" "$ZR" 2>/dev/null | tail -1
  SRCMSG="$INJ"
else
  java -jar tools/v2fhir/target/v2fhir.jar "$INJ" "$CONV" "$ZONE" 2>/dev/null | tail -1
  SRCMSG="$INJ"
fi
T2=$(date +%s); echo "convert: $((T2-T1))s"
: > "results/raw/assemble_$LABEL.jsonl"
for d in $(python3 -c "import json;print(' '.join(json.load(open('$INJ/run.json'))['touched_folders']))"); do
  [ -d "$SRCMSG/$d" ] || continue   # an absorbed patient's folder no longer exists in the defective stream
  python3 scripts/assemble_patient.py "$SRCMSG/$d" "$CONV/$d" "$ASM/new/$d.json" "$ASM/st0/$d.json" "$IDX" >> "results/raw/assemble_$LABEL.jsonl"
done
T3=$(date +%s); echo "assemble: $((T3-T2))s; new bundles $(ls "$ASM/new" | wc -l | tr -d ' ')"
# splice: clean bundles for untouched patients (symlinks), new bundles for touched groups
mkdir -p "$ASM/run"; python3 - "$INJ/run.json" "pkgs/v2asm/$CLEAN/A" "$ASM/new" "$ASM/run" <<'PY'
import json,sys,os,glob
touched=set(json.load(open(sys.argv[1]))["touched_folders"]); clean,new,run=sys.argv[2:5]; n=0
for f in glob.glob(os.path.join(clean,"*.json")):
    if os.path.basename(f)[:-5] not in touched: os.symlink(os.path.abspath(f), os.path.join(run,os.path.basename(f))); n+=1
m=0
for f in glob.glob(os.path.join(new,"*.json")): os.symlink(os.path.abspath(f), os.path.join(run,os.path.basename(f))); m+=1
print(f"splice: {n} clean + {m} new = {n+m} bundles")
PY
for M in cms165 cms122; do
  DIR="$ASM/run"; REF="rt_${CLEAN}_A_${M}"; LAB="rt_${LABEL}_${M}"
  if [ "$SCOPE" = "ipp" ]; then
    DIR="$ASM/run_$M"; mkdir -p "$DIR"; IDS=$([ "$M" = cms165 ] && echo "${IPP_IDS_165:-results/raw/direct_ipp_ids.txt}" || echo "${IPP_IDS_122:-results/raw/direct_cms122_ipp_ids.txt}")  # holdout: its own lists
    while read -r id || [ -n "$id" ]; do [ -n "$id" ] && [ -e "$ASM/run/$id.json" ] && ln -s "$(cd "$ASM/run" && pwd)/$id.json" "$DIR/$id.json"; done < "$IDS"
  fi
  if [ "$SCOPE" = "touched" ]; then   # MeasureReport-level splice (run plan 2026-12-14): score the touched closure only, reuse the clean arm elsewhere
    python3 scripts/score_batches.py --bundle "pkgs/${M}_ecqm-fhir-update-2025.json" --patients "$ASM/new" --label "${LAB}_tch" --batch 500 --workers "$W" | grep TOTAL | sed "s/^/  touched /"
    python3 scripts/splice_scores.py "$REF" "${LAB}_tch" "$LAB" "$INJ/run.json" "$ASM/new"
  else
    python3 scripts/score_batches.py --bundle "pkgs/${M}_ecqm-fhir-update-2025.json" --patients "$DIR" --label "$LAB" --batch 500 --workers "$W" | grep TOTAL
  fi
  if [ "$SCOPE" = "both" ]; then      # per-class gate: full-population scoring (above) against the spliced scoring, exact per patient and component
    python3 scripts/score_batches.py --bundle "pkgs/${M}_ecqm-fhir-update-2025.json" --patients "$ASM/new" --label "${LAB}_tch" --batch 500 --workers "$W" | grep TOTAL | sed "s/^/  touched /"
    python3 scripts/splice_scores.py "$REF" "${LAB}_tch" "${LAB}_sp" "$INJ/run.json" "$ASM/new"
    python3 scripts/check_splice.py "$LAB" "${LAB}_sp" "$DIR" | sed "s/^/  $M /"
  fi
  if [ "$SCOPE" = "ipp" ]; then python3 scripts/compare_arms.py "$REF" "$LAB" --map-dir "$DIR" --subset-to-test | grep -E "^\| " | grep -v "^| class\|^| ---" | sed "s/^/  $M /"
  else python3 scripts/compare_arms.py "$REF" "$LAB" --map-dir "$DIR" | grep -E "^\| " | grep -v "^| class\|^| ---" | sed "s/^/  $M /"; fi
  python3 scripts/bootstrap_components.py "$REF" "$LAB" 2000 20261208 --manifest "$INJ/manifest.csv" | sed "s/^/  $M /"
done
T4=$(date +%s); echo "score+compare: $((T4-T3))s; total $((T4-T0))s"
python3 - "$LABEL" "$CLS" "$SEV" "$SEED" "$SCOPE" "$CLEAN" "$INJ/run.json" $((T1-T0)) $((T2-T1)) $((T3-T2)) $((T4-T3)) <<'PY'
import json,sys; a=sys.argv[1:]; r=json.load(open(a[6]))
json.dump({"label":a[0],"cls":a[1],"severity":float(a[2]),"seed":int(a[3]),"scope":a[4],"clean":a[5],"zone":r["zone"],"units":r["units"],"touched_count":r["touched_count"],"manifest_rows":r["manifest_rows"],
           "seconds":{"inject":int(a[7]),"convert":int(a[8]),"assemble":int(a[9]),"score_compare":int(a[10])}}, open(f"results/raw/run_{a[0]}.json","w"), indent=1)
PY
