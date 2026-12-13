#!/bin/bash
# Structural-loss arms with the current generator, converter and assembly (registry rows 1 to 3; prespecified 2026-12-08 and 2026-12-10).
# 1. arm B: PV1-4 without a code system (generator --arm B); full round trip, both measures.  label sB
# 2. rule-2-only: arm A bundles re-assembled WITHOUT the stage 4d side channel (from the cm3 converter output); CMS165.  label r2only
# 3. SPM-absent: lab ORU without SPM (GENFLAGS=--no-spm); full round trip, both measures.  label sSPM
# Usage: bash scripts/run_structural_arms.sh   (about 4 hours; log results/raw/run_structural_arms.log)
set -uo pipefail; cd "$(dirname "$0")/.."
{
echo "start $(date -u +%FT%TZ)"
echo "===== arm B"
bash scripts/run_roundtrip2.sh B pkgs/synthea/trim_all sB 0 4
echo "===== rule-2-only (no side channel), from cm3 converter output"
bash scripts/run_assemble_score.sh cm3 A r2only 4
echo "===== SPM-absent"
GENFLAGS=--no-spm bash scripts/run_roundtrip2.sh A pkgs/synthea/trim_all sSPM 0 4
for LA in sB:B sSPM:A; do L=${LA%%:*}; AR=${LA##*:}; for M in cms165 cms122; do python3 scripts/compare_arms.py direct_${M}_all rt_${L}_${AR}_${M} --map-dir pkgs/v2asm/${L}/${AR} 2>/dev/null | grep -A8 "| class" | sed "s/^/${L} ${M}: /"; done; done
python3 scripts/compare_arms.py direct_cms165_all rt_r2only_A --map-dir pkgs/v2asm/r2only/A | grep -A8 "| class" | sed "s/^/r2only cms165: /"
python3 scripts/cms122_routes.py rt_sSPM_A_cms122 pkgs/v2asm/sSPM/A pkgs/cms122_ecqm-fhir-update-2025.json --workers 4 2>&1 | grep -E "^\| " | sed "s/^/sSPM routes: /"
echo "end $(date -u +%FT%TZ)"
} > results/raw/run_structural_arms.log 2>&1
