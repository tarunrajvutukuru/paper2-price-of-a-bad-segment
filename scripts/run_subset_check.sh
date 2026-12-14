#!/bin/bash
# Stage 6 check: subset reconversion equals full reconversion (injector spec section 7). For one class at one seed, inject once, then
# (a) subset path as scripts/run_injected.sh does it: convert and assemble only the touched folders, splice with the clean arm's bundles;
# (b) full path: convert the whole defective stream and assemble every folder. Compare the two bundle sets in canonical form (scripts/canon_bundle.py: converter-minted ids and conversion timestamps masked; nothing else).
# Usage: bash scripts/run_subset_check.sh LABEL CLS SEVERITY SEED [CLEAN=cm3]   (expected: identical for every class; ~1 h each, full conv removed after)
set -euo pipefail; cd "$(dirname "$0")/.."
LABEL="$1"; CLS="$2"; SEV="$3"; SEED="$4"; CLEAN="${5:-cm3}"
INJ="pkgs/v2inj/$LABEL"; CS="pkgs/v2conv/sub_$LABEL"; CF="pkgs/v2conv/full_$LABEL"; AS="pkgs/v2asm/sub_$LABEL"; AF="pkgs/v2asm/full_$LABEL"; IDX="results/raw/synthea_index.json"
T0=$(date +%s); rm -rf "$INJ" "$CS" "$CF" "$AS" "$AF"; mkdir -p "$CS" "$CF" "$AS/new" "$AS/st0" "$AS/run" "$AF/run" "$AF/st0" results/raw
python3 scripts/inject.py --src "pkgs/v2/$CLEAN/A" --out "$INJ" --cls "$CLS" --severity "$SEV" --seed "$SEED" > "results/raw/inject_$LABEL.json"
ZONE=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone'])")
# the defective stream in full: untouched folders are the clean arm's, touched folders the injector's (file-level symlinks; folder symlinks are not walked by the converter)
FULL="pkgs/v2inj/_full_$LABEL"; rm -rf "$FULL"; mkdir -p "$FULL"
python3 - "$INJ" "pkgs/v2/$CLEAN/A" "$FULL" <<'PY'
import json,sys,os; inj,clean,full=sys.argv[1:4]; touched=set(json.load(open(os.path.join(inj,"run.json")))["touched_folders"]); n=m=0
import glob
def link_folder(srcd, d):  # file-level symlinks: the converter's directory walk does not follow symlinked folders
    os.makedirs(os.path.join(full,d), exist_ok=True)
    for f in glob.glob(os.path.join(srcd,"*.hl7")): os.symlink(os.path.abspath(f), os.path.join(full,d,os.path.basename(f)))
for d in sorted(os.listdir(clean)):
    if not os.path.isdir(os.path.join(clean,d)): continue
    if d in touched:
        if os.path.isdir(os.path.join(inj,d)): link_folder(os.path.join(inj,d), d); m+=1
    else: link_folder(os.path.join(clean,d), d); n+=1
print(f"full stream: {n} clean folders + {m} touched folders (file symlinks)")
PY
T1=$(date +%s); echo "inject: $((T1-T0))s"
if [ "$CLS" = "TZb" ]; then
  ZR=$(python3 -c "import json;print(json.load(open('$INJ/run.json'))['zone_right'])"); ST="pkgs/v2inj/_stage_$LABEL"; rm -rf "$ST"; mkdir -p "$ST/wrong" "$ST/right"
  python3 - "$FULL" "$INJ" "$ST" <<'PY'
import sys,os,glob; full,inj,st=sys.argv[1:4]; wrong=set(open(os.path.join(inj,"zone_wrong.txt")).read().split())
for d in sorted(os.listdir(full)):
    for f in sorted(glob.glob(os.path.join(full,d,"*.hl7"))):
        rel=os.path.join(d,os.path.basename(f)); dest=os.path.join(st,"wrong" if rel in wrong else "right",rel); os.makedirs(os.path.dirname(dest),exist_ok=True); os.symlink(os.path.realpath(f),dest)
PY
  java -jar tools/v2fhir/target/v2fhir.jar "$ST/wrong" "$CF" "$ZONE" 2>/dev/null | tail -1
  java -jar tools/v2fhir/target/v2fhir.jar "$ST/right" "$CF" "$ZR" 2>/dev/null | tail -1
  java -jar tools/v2fhir/target/v2fhir.jar "$ST/wrong" "$CS" "$ZONE" 2>/dev/null | tail -1
  python3 - "$INJ" "$ST" "$CS" "$ZR" <<'PY'
import sys,os,glob,json,subprocess; inj,st,cs,zr=sys.argv[1:5]; touched=set(json.load(open(os.path.join(inj,"run.json")))["touched_folders"])
sub=st+"_subright"; os.makedirs(sub,exist_ok=True)
for d in touched:
    for f in glob.glob(os.path.join(st,"right",d,"*.hl7")):
        os.makedirs(os.path.join(sub,d), exist_ok=True); os.symlink(os.path.realpath(f), os.path.join(sub,d,os.path.basename(f)))
print(subprocess.run(["java","-jar","tools/v2fhir/target/v2fhir.jar",sub,cs,zr],capture_output=True,text=True).stdout.strip().splitlines()[-1])
PY
else
  java -jar tools/v2fhir/target/v2fhir.jar "$FULL" "$CF" "$ZONE" 2>/dev/null | tail -1
  java -jar tools/v2fhir/target/v2fhir.jar "$INJ" "$CS" "$ZONE" 2>/dev/null | tail -1
fi
T2=$(date +%s); echo "convert full+subset: $((T2-T1))s"
for d in $(python3 -c "import json;print(' '.join(json.load(open('$INJ/run.json'))['touched_folders']))"); do
  [ -d "$INJ/$d" ] || continue
  python3 scripts/assemble_patient.py "$INJ/$d" "$CS/$d" "$AS/new/$d.json" "$AS/st0/$d.json" "$IDX" > /dev/null
done
python3 - "$INJ/run.json" "pkgs/v2asm/$CLEAN/A" "$AS/new" "$AS/run" <<'PY'
import json,sys,os,glob
touched=set(json.load(open(sys.argv[1]))["touched_folders"]); clean,new,run=sys.argv[2:5]
for f in glob.glob(os.path.join(clean,"*.json")):
    if os.path.basename(f)[:-5] not in touched: os.symlink(os.path.abspath(f), os.path.join(run,os.path.basename(f)))
for f in glob.glob(os.path.join(new,"*.json")): os.symlink(os.path.abspath(f), os.path.join(run,os.path.basename(f)))
PY
T3=$(date +%s); echo "assemble subset: $((T3-T2))s"
for d in $(ls "$FULL"); do
  python3 scripts/assemble_patient.py "$FULL/$d" "$CF/$d" "$AF/run/$d.json" "$AF/st0/$d.json" "$IDX" > /dev/null
done
T4=$(date +%s); echo "assemble full: $((T4-T3))s"
python3 - "$AS/run" "$AF/run" "$LABEL" <<'PY'
import sys,os,glob,hashlib; a,b,label=sys.argv[1:4]; sys.path.insert(0,"scripts"); from canon_bundle import canon_text
def h(p): return hashlib.sha256(canon_text(os.path.realpath(p)).encode()).hexdigest()  # canonical form: converter ids and conversion times masked
A={os.path.basename(f):h(f) for f in glob.glob(os.path.join(a,"*.json"))}; B={os.path.basename(f):h(f) for f in glob.glob(os.path.join(b,"*.json"))}
only_a=sorted(set(A)-set(B)); only_b=sorted(set(B)-set(A)); diff=sorted(k for k in A if k in B and A[k]!=B[k])
print(f"subset bundles {len(A)}; full bundles {len(B)}; only subset {len(only_a)}; only full {len(only_b)}; differing {len(diff)}")
print("RESULT:", "PASS" if not only_a and not only_b and not diff else "FAIL"); open(f"results/raw/subset_check_{label}.txt","w").write(f"{label}: subset {len(A)} full {len(B)} only_subset {len(only_a)} only_full {len(only_b)} differing {len(diff)} {'PASS' if not only_a and not only_b and not diff else 'FAIL'}\n" + "".join(f"  diff {k}\n" for k in diff[:20]) + "".join(f"  only_subset {k}\n" for k in only_a[:20]) + "".join(f"  only_full {k}\n" for k in only_b[:20]))
PY
T5=$(date +%s); echo "compare: $((T5-T4))s; total $((T5-T0))s"
[ "${KEEP:-0}" = "1" ] || rm -rf "$CF" "$AF" "$FULL" "pkgs/v2inj/_stage_$LABEL" "pkgs/v2inj/_stage_${LABEL}_subright"
