#!/bin/bash
# Fresh-clone dry run (pre-tag item): clone the repository into a new directory, build the converter wrapper, rebuild the two measure
# bundles from VSAC under the pinned manifest and compare their hashes with this working copy's, reproduce the CMS165 verification deck
# (16/16) and the CMS2 official test cases (36/36) in the engine, reproduce the session 10 converter probes, and invert an injection on
# the committed join-proof fixtures. Second converter (added 2026-12-17): fetch microsoft/FHIR-Converter at the pinned commit inside the
# clone, build its CLI, recompute the shipped template directory hash and the author template hash, rerun the 17 PRB branch probes (gate: second
# converter equals the first on all 198 fields) and the two-zone probe (gate: every data line equal to the committed probe record). Inputs the repository does not carry (eCQI packages, CMS2 test cases) are copied from this working copy
# and listed. The population is not regenerated (that is the post-submission full reproduction).
# Every report the tools write goes to /tmp/dry_scratch (P2_SCRATCH); the deck is regenerated in /tmp and compared with the committed one
# (its resource ids are random UUIDs, renumbered for the comparison); the test cases run on the committed deck; the run fails unless the
# clone's tree is clean at the end.
# Usage: bash scripts/dry_run_fresh_clone.sh [DEST=~/paper2_dryrun]
set -uo pipefail; SRC="$(cd "$(dirname "$0")/.." && pwd)"; DEST="${1:-$HOME/paper2_dryrun}"; T0=$(date +%s); LOG="$SRC/evidence/dry_run_fresh_clone_$(date +%F).txt"
rm -rf "$DEST"; git clone -q "https://github.com/tarunrajvutukuru/paper2-price-of-a-bad-segment.git" "$DEST" || { echo "clone failed"; exit 1; }
cd "$DEST"; export P2_SCRATCH=/tmp/dry_scratch; rm -rf "$P2_SCRATCH" /tmp/dry_deck; mkdir -p "$P2_SCRATCH"  # every report a tool writes goes here, not into the clone
echo "clone at $(git rev-parse --short HEAD) $(date '+%F %T')" | tee "$LOG"
( cd tools/v2fhir && mvn -q package 2>&1 | tail -2 ); [ -s tools/v2fhir/target/v2fhir.jar ] && echo "converter wrapper built" | tee -a "$LOG" || { echo "converter build FAILED" | tee -a "$LOG"; exit 1; }
mkdir -p pkgs; cp -r "$SRC/pkgs/cms165" "$SRC/pkgs/cms122" "$SRC/pkgs/cms2" "$SRC/pkgs/tc" pkgs/; echo "copied inputs: pkgs/cms165, pkgs/cms122, pkgs/cms2 (eCQI packages), pkgs/tc (CMS2 test cases)" | tee -a "$LOG"
for M in cms165 cms122 cms2; do
  python3 scripts/build_bundle.py --measure-dir "pkgs/$M" --manifest ecqm-fhir-update-2025 > "/tmp/dry_bundle_$M.txt" 2>&1
  [ -s "pkgs/${M}_ecqm-fhir-update-2025.json" ] || { echo "bundle $M: build FAILED (VSAC key or network); last lines:" | tee -a "$LOG"; tail -3 "/tmp/dry_bundle_$M.txt" | tee -a "$LOG"; exit 1; }
  A=$(shasum -a 256 "pkgs/${M}_ecqm-fhir-update-2025.json" | cut -c1-16); B=$(shasum -a 256 "$SRC/pkgs/${M}_ecqm-fhir-update-2025.json" | cut -c1-16)
  if [ "$A" = "$B" ]; then echo "bundle $M: rebuilt from VSAC, sha256 $A = working copy" | tee -a "$LOG"
  else echo "bundle $M: rebuilt sha256 $A differs from working copy $B (comparing value-set contents)" | tee -a "$LOG"
    python3 - "pkgs/${M}_ecqm-fhir-update-2025.json" "$SRC/pkgs/${M}_ecqm-fhir-update-2025.json" <<'PY' | tee -a "$LOG"
import json,sys
def vs(p):
    b=json.load(open(p)); out={}
    for e in b["entry"]:
        r=e["resource"]
        if r["resourceType"]=="ValueSet": out[r.get("url")]=sorted((c.get("system"),c.get("code")) for c in r.get("expansion",{}).get("contains",[]))
    return out
a,b=vs(sys.argv[1]),vs(sys.argv[2]); diff=[u for u in set(a)|set(b) if a.get(u)!=b.get(u)]
print(f"  value sets {len(a)} vs {len(b)}; differing expansions: {len(diff)}"); [print("   ",u) for u in diff[:10]]
if diff or len(a) != len(b): print("  value sets: FAIL")
PY
  fi
done
grep -q "value sets: FAIL" "$LOG" && exit 1
DECK_OUT=/tmp/dry_deck python3 scripts/make_cms165_deck.py > /dev/null
python3 - <<'PYD' | tee -a "$LOG"
import glob, os, re
U = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
def canon(p):
    t = open(p).read(); m = {}
    for u in U.findall(t): m.setdefault(u, f"ID{len(m)}")
    return U.sub(lambda x: m[x.group(0)], t)
a = sorted(glob.glob("tests/cms165_deck/*/*.json")); b = sorted(glob.glob("/tmp/dry_deck/*/*.json"))
same = [x for x, y in zip(a, b) if os.path.basename(x) == os.path.basename(y) and canon(x) == canon(y)]
print(f"CMS165 deck regenerated outside the tree: {len(b)} cases, {len(same)} equal to the committed deck with random resource ids renumbered: " + ("PASS" if len(a) == len(b) == len(same) == 16 else "FAIL"))
PYD
grep -q "deck .*: FAIL" "$LOG" && exit 1
python3 scripts/run_testcases.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --cases tests/cms165_deck --label dry_cms165_deck 2>&1 | grep -iE "pass|match|/16" | tail -2 | tee -a "$LOG"; grep -q "dry_cms165_deck: 16 of 16 test cases MATCH" "$LOG" || { echo "CMS165 deck: FAIL" | tee -a "$LOG"; exit 1; }
python3 scripts/run_testcases.py --bundle pkgs/cms2_ecqm-fhir-update-2025.json --cases pkgs/tc --label dry_cms2 2>&1 | grep -iE "pass|match|/36" | tail -2 | tee -a "$LOG"; grep -q "dry_cms2: 36 of 36 test cases MATCH" "$LOG" || { echo "CMS2 cases: FAIL" | tee -a "$LOG"; exit 1; }
rm -rf /tmp/dry_probe; java -jar tools/v2fhir/target/v2fhir.jar tests/v2_probe_session10 /tmp/dry_probe America/New_York 2>/dev/null | tail -1 | tee -a "$LOG"
V=$(cd tests/v2_probe_session10 && ls -d */ | head -1 | tr -d /); MRN=$(ls "tests/v2_probe_session10/$V" | head -1); python3 scripts/inspect_probe3.py /tmp/dry_probe "$MRN" 2>/dev/null | grep -v "pairs compared" > /tmp/dry_probe_systems.txt; if diff -q /tmp/dry_probe_systems.txt tests/v2_probe_session10_expected_systems.txt > /dev/null; then N=$(wc -l < tests/v2_probe_session10_expected_systems.txt | tr -d " "); echo "probes: $N of $N match recorded pattern: PASS" | tee -a "$LOG"; else echo "probes: MISMATCH against recorded pattern" | tee -a "$LOG"; diff /tmp/dry_probe_systems.txt tests/v2_probe_session10_expected_systems.txt | tee -a "$LOG"; exit 1; fi
rm -rf /tmp/dry_inj; python3 scripts/inject.py --src tests/dry_run_stream --out /tmp/dry_inj --cls NV --severity 0.5 --seed 7 > /dev/null; INV=$(python3 scripts/invert_injection.py tests/dry_run_stream /tmp/dry_inj | grep "files compared"); echo "$INV" | tee -a "$LOG"; C=$(echo "$INV" | sed -E "s/.*files compared ([0-9]+).*/\1/"); X=$(echo "$INV" | sed -E "s/.*differing ([0-9]+).*/\1/"); [ "$C" -gt 0 ] && [ "$X" -eq 0 ] && echo "inversion: $C files compared, 0 differing: PASS" | tee -a "$LOG" || { echo "inversion FAIL (compared $C, differing $X)" | tee -a "$LOG"; exit 1; }
C2C=5af2dcf72317fe2d9bbf35602b29c631854c044a; export DOTNET_ROOT="$HOME/.dotnet"; export PATH="$HOME/.dotnet:$PATH"; export DOTNET_CLI_TELEMETRY_OPTOUT=1
git clone -q --filter=blob:none https://github.com/microsoft/FHIR-Converter.git tools/fhir-converter && git -C tools/fhir-converter checkout -q "$C2C" || { echo "second converter fetch FAILED" | tee -a "$LOG"; exit 1; }
echo "second converter fetched at $(git -C tools/fhir-converter rev-parse --short=7 HEAD) (pinned 5af2dcf)" | tee -a "$LOG"
dotnet build -c Release tools/fhir-converter/src/Microsoft.Health.Fhir.Liquid.Converter.Tool > /tmp/dry_c2_build.txt 2>&1
[ -s tools/fhir-converter/src/Microsoft.Health.Fhir.Liquid.Converter.Tool/bin/Release/net8.0/Microsoft.Health.Fhir.Liquid.Converter.Tool.dll ] && echo "second converter CLI built (.NET SDK $(dotnet --version))" | tee -a "$LOG" || { echo "second converter build FAILED" | tee -a "$LOG"; tail -5 /tmp/dry_c2_build.txt | tee -a "$LOG"; exit 1; }
PINS=$(python3 - <<'PY2'

import glob, hashlib, os
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
b = "tools/fhir-converter/data/Templates/Hl7v2"; fl = [x for x in glob.glob(b + "/**/*", recursive=True) if os.path.isfile(x)]
rel = sorted("./" + os.path.relpath(x, b) for x in fl); d = hashlib.sha256("".join(f"{sha(os.path.join(b, r[2:]))}  {r}\n" for r in rel).encode()).hexdigest()
t = sha("tools/c2_templates/PPR_PC1.liquid")
print(f"shipped templates: {len(fl)} files, dir hash {d[:16]}: " + ("PASS" if len(fl) == 916 and d.startswith("b1abbd0fb1651482") else "FAIL (pinned 916, b1abbd0fb1651482)"))
print(f"author template: {t[:16]}: " + ("PASS" if t.startswith("e6e96e6946e754e2") else "FAIL (pinned e6e96e6946e754e2)"))
PY2
); echo "$PINS" | tee -a "$LOG"; case "$PINS" in *FAIL*) echo "template pins FAIL" | tee -a "$LOG"; exit 1;; esac
python3 scripts/make_prb_branch_probes.py > /dev/null; PS=$(git status --porcelain tests/v2_probe_prb_branches tests/v2_probe_prb_branches_expected.json); [ -z "$PS" ] && echo "PRB probes regenerated byte-identical to the committed ones" | tee -a "$LOG" || { echo "PRB probes differ from committed: $PS" | tee -a "$LOG"; exit 1; }
rm -rf /tmp/dry_prb_c1 /tmp/dry_prb_c2; java -jar tools/v2fhir/target/v2fhir.jar tests/v2_probe_prb_branches /tmp/dry_prb_c1 America/New_York > /dev/null 2>&1
MSG_DIR=pkgs/v2/prbprobe/A OUT_DIR=/tmp/dry_prb_c2 bash scripts/run_convert_c2.sh prbprobe A plus America/New_York > /dev/null 2>&1
PRB=$(python3 scripts/compare_prb_branches.py /tmp/dry_prb_c1 /tmp/dry_prb_c2 tests/v2_probe_prb_branches_expected.json | tail -1); echo "PRB branch probes: $PRB" | tee -a "$LOG"
echo "$PRB" | grep -q "conditions 18; fields compared 198; c2!=c1 0; c1!=expectation 0" && echo "PRB branch probes: PASS" | tee -a "$LOG" || { echo "PRB branch probes: FAIL" | tee -a "$LOG"; exit 1; }
ZREF="$SRC/evidence/c2_zone_probe_2026-12-17.txt"; bash scripts/c2_zone_probe.sh > /dev/null 2>&1; ZNEW=$(ls -t "$P2_SCRATCH"/c2_zone_probe_*.txt | head -1)
if diff <(tail -n +2 "$ZNEW") <(tail -n +2 "$ZREF") > /tmp/dry_zone_diff.txt; then echo "two-zone probe: $(( $(wc -l < "$ZREF") - 1 )) data lines equal to the committed record: PASS" | tee -a "$LOG"; else echo "two-zone probe: MISMATCH" | tee -a "$LOG"; cat /tmp/dry_zone_diff.txt | tee -a "$LOG"; exit 1; fi
TREE=$(git status --porcelain); if [ -z "$TREE" ]; then echo "clone tree clean after the run: PASS" | tee -a "$LOG"; else echo "clone tree NOT clean after the run: FAIL" | tee -a "$LOG"; echo "$TREE" | head -20 | tee -a "$LOG"; exit 1; fi
grep -E -q "FAIL|MISMATCH|Traceback|No such file" "$LOG" && { echo "a FAIL line is in the log: the run is not valid" | tee -a "$LOG"; exit 1; }
echo "dry run total $(( $(date +%s) - T0 ))s" | tee -a "$LOG"; echo "log: $LOG"
