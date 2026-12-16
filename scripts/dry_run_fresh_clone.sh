#!/bin/bash
# Fresh-clone dry run (pre-tag item): clone the repository into a new directory, build the converter wrapper, rebuild the two measure
# bundles from VSAC under the pinned manifest and compare their hashes with this working copy's, reproduce the CMS165 verification deck
# (16/16) and the CMS2 official test cases (36/36) in the engine, reproduce the session 10 converter probes, and invert an injection on
# the committed join-proof fixtures. Inputs the repository does not carry (eCQI packages, CMS2 test cases) are copied from this working copy
# and listed. The population is not regenerated (that is the post-submission full reproduction).
# Usage: bash scripts/dry_run_fresh_clone.sh [DEST=~/paper2_dryrun]
set -uo pipefail; SRC="$(cd "$(dirname "$0")/.." && pwd)"; DEST="${1:-$HOME/paper2_dryrun}"; T0=$(date +%s); LOG="$SRC/evidence/dry_run_fresh_clone_$(date +%F).txt"
rm -rf "$DEST"; git clone -q "https://github.com/tarunrajvutukuru/paper2-price-of-a-bad-segment.git" "$DEST" || { echo "clone failed"; exit 1; }
cd "$DEST"; echo "clone at $(git rev-parse --short HEAD) $(date '+%F %T')" | tee "$LOG"
( cd tools/v2fhir && mvn -q package 2>&1 | tail -2 ); [ -s tools/v2fhir/target/v2fhir.jar ] && echo "converter wrapper built" | tee -a "$LOG" || { echo "converter build FAILED" | tee -a "$LOG"; exit 1; }
mkdir -p pkgs; cp -r "$SRC/pkgs/cms165" "$SRC/pkgs/cms122" "$SRC/pkgs/cms2" "$SRC/pkgs/tc" pkgs/; echo "copied inputs: pkgs/cms165, pkgs/cms122, pkgs/cms2 (eCQI packages), pkgs/tc (CMS2 test cases)" | tee -a "$LOG"
for M in cms165 cms122 cms2; do
  python3 scripts/build_bundle.py --measure-dir "pkgs/$M" --manifest ecqm-fhir-update-2025 > /dev/null 2>&1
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
PY
  fi
done
python3 scripts/make_cms165_deck.py > /dev/null; python3 scripts/run_testcases.py --bundle pkgs/cms165_ecqm-fhir-update-2025.json --cases tests/cms165_deck --label dry_cms165_deck 2>&1 | grep -iE "pass|match|/16" | tail -2 | tee -a "$LOG"
python3 scripts/run_testcases.py --bundle pkgs/cms2_ecqm-fhir-update-2025.json --cases pkgs/tc --label dry_cms2 2>&1 | grep -iE "pass|match|/36" | tail -2 | tee -a "$LOG" || true
rm -rf /tmp/dry_probe; java -jar tools/v2fhir/target/v2fhir.jar tests/v2_probe_session10 /tmp/dry_probe America/New_York 2>/dev/null | tail -1 | tee -a "$LOG"
V=$(cd tests/v2_probe_session10 && ls -d */ | head -1 | tr -d /); MRN=$(ls "tests/v2_probe_session10/$V" | head -1); python3 scripts/inspect_probe3.py /tmp/dry_probe "$MRN" 2>/dev/null | grep -v "pairs compared" > /tmp/dry_probe_systems.txt; if diff -q /tmp/dry_probe_systems.txt tests/v2_probe_session10_expected_systems.txt > /dev/null; then echo "probes: $(wc -l < tests/v2_probe_session10_expected_systems.txt | tr -d \" \") of $(wc -l < tests/v2_probe_session10_expected_systems.txt | tr -d \" \") match recorded pattern: PASS" | tee -a "$LOG"; else echo "probes: MISMATCH against recorded pattern" | tee -a "$LOG"; diff /tmp/dry_probe_systems.txt tests/v2_probe_session10_expected_systems.txt | tee -a "$LOG"; exit 1; fi
rm -rf /tmp/dry_inj; python3 scripts/inject.py --src tests/dry_run_stream --out /tmp/dry_inj --cls NV --severity 0.5 --seed 7 > /dev/null; INV=$(python3 scripts/invert_injection.py tests/dry_run_stream /tmp/dry_inj | grep "files compared"); echo "$INV" | tee -a "$LOG"; C=$(echo "$INV" | sed -E "s/.*files compared ([0-9]+).*/\1/"); X=$(echo "$INV" | sed -E "s/.*differing ([0-9]+).*/\1/"); [ "$C" -gt 0 ] && [ "$X" -eq 0 ] && echo "inversion: $C files compared, 0 differing: PASS" | tee -a "$LOG" || { echo "inversion FAIL (compared $C, differing $X)" | tee -a "$LOG"; exit 1; }
echo "dry run total $(( $(date +%s) - T0 ))s" | tee -a "$LOG"; echo "log: $LOG"
