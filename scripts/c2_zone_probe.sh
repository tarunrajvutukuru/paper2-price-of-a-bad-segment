#!/bin/bash
# Two-zone probe for the receiver time-zone class (TZb) under c2+: three offset-less messages of the clean form (an A04 visit, an ORU with
# SPM-4, a PPR problem) converted by both converters under America/New_York and under America/Los_Angeles. Prints, per converter and zone,
# the dates the measures read (Encounter period, Observation effective, Condition onset and recordedDate). The question: does each converter
# write the run zone's offset on an offset-less HL7 time, so that a wrong receiver zone shifts the same instants in both arms?
# Usage: bash scripts/c2_zone_probe.sh   (writes evidence/c2_zone_probe_<date>.txt)
set -uo pipefail; cd "$(dirname "$0")/.."
OUT="${P2_SCRATCH:-evidence}/c2_zone_probe_$(date +%F).txt"  # P2_SCRATCH: the clean-clone dry run writes outside the tree
J=tools/v2fhir/target/v2fhir.jar
F=tests/v2_probe_zone; T=pkgs/v2/zoneprobe/A/Z0001; rm -rf "$F" "$T"; mkdir -p "$F" "$T"
cp tests/v2_probe_a40/0000_adt_A04.hl7 "$T/0000_adt_A04.hl7"
cp tests/v2_probe_spm4/with_spm4.hl7 "$T/0001_oru_R01.hl7"
cp tests/v2_probe_prb_branches/B00_ppr_PC1.hl7 "$T/0002_ppr_PC1.hl7"
cp "$T"/*.hl7 "$F/"
echo "# Two-zone probe, $(date +%F), HEAD $(git rev-parse --short HEAD), author template $(shasum -a 256 tools/c2_templates/PPR_PC1.liquid | cut -c1-16)" > "$OUT"
for Z in America/New_York America/Los_Angeles; do
  zl=$(echo "$Z" | tr '/' '_'); rm -rf "/tmp/zp_c1_$zl" "/tmp/zp_c2_$zl"
  java -jar "$J" "$F" "/tmp/zp_c1_$zl" "$Z" 2>/dev/null | tail -1 > /dev/null
  N1=$(find "/tmp/zp_c1_$zl" -name "*.json" 2>/dev/null | wc -l | tr -d " "); [ "$N1" -eq 3 ] || { echo "first converter wrote $N1 of 3 files under $Z: FAIL"; exit 1; }
  MSG_DIR="pkgs/v2/zoneprobe/A" OUT_DIR="/tmp/zp_c2_$zl" bash scripts/run_convert_c2.sh zone "$zl" plus "$Z" > /dev/null
  for arm in c1 c2; do
    python3 - "/tmp/zp_${arm}_$zl" "$arm" "$Z" >> "$OUT" <<'PY'
import json, sys, glob, os
d, arm, z = sys.argv[1:4]
for fp in sorted(glob.glob(os.path.join(d, "**", "*.json"), recursive=True)):
    if fp.endswith("r_steps.json"): continue
    o = json.load(open(fp))
    if isinstance(o, dict) and "FhirResource" in o: o = o["FhirResource"]; o = json.loads(o) if isinstance(o, str) else o
    for e in o.get("entry", []):
        r = e["resource"]; t = r["resourceType"]
        if t == "Encounter": v = f"period {r.get('period', {}).get('start')} to {r.get('period', {}).get('end')}"
        elif t == "Observation": v = f"effective {r.get('effectiveDateTime')}"
        elif t == "Condition": v = f"onset {r.get('onsetDateTime')} recorded {r.get('recordedDate')}"
        else: continue
        print(f"{arm} {z:20} {os.path.basename(fp)[:22]:22} {t:11} {v}")
PY
  done
done
rm -rf pkgs/v2/zoneprobe "/tmp/c2_work_plus_zone_"*
cat "$OUT"
