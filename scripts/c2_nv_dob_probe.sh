#!/bin/bash
# NV and DOB behaviour probe for the c2+ direction table (2026-12-17, before any c2+ defect row): three clean-form messages edited exactly as
# scripts/inject.py edits them (NV: OBX-5 emptied on every OBX whose OBX-3 is 8480-6, 8462-4 or 4548-4; DOB: PID-7 emptied), converted by
# both converters. Prints, per converter: each Observation with its code, value and components, and each Patient's birthDate.
# The question for CMS122: does the converter keep a value-less HbA1c Observation (route 1, "assessment without result", as the first
# converter does) or drop it (route 3)? Usage: bash scripts/c2_nv_dob_probe.sh   (writes evidence/c2_nv_dob_probe_<date>.txt)
set -uo pipefail; cd "$(dirname "$0")/.."
OUT="evidence/c2_nv_dob_probe_$(date +%F).txt"; J=tools/v2fhir/target/v2fhir.jar; Z=America/New_York
F=tests/v2_probe_nv_dob; T=pkgs/v2/nvdobprobe/A/Q0001; rm -rf "$F" "$T"; mkdir -p "$F" "$T"
python3 - "$T" <<'PY'
import sys, os
T = sys.argv[1]; CODES = {"8480-6", "8462-4", "4548-4"}
def edit(src, dst, fn):
    S = open(src, newline="").read().replace("\n", "\r").split("\r"); out = []
    for l in S:
        if l: out.append(fn(l))
    open(os.path.join(T, dst), "w", newline="").write("\r".join(out) + "\r")
def setf(l, i, v):
    p = l.split("|"); p += [""] * (i + 1 - len(p)); p[i] = v; return "|".join(p)
def nv(l): return setf(l, 5, "") if l.startswith("OBX|") and l.split("|")[3].split("^")[0] in CODES else l
def dob(l): return setf(l, 7, "") if l.startswith("PID|") else l
edit("tests/v2_probe_spm4/with_spm4.hl7", "0000_oru_R01.hl7", nv)      # HbA1c, value emptied
edit("tests/v2_probe_spm4/without_spm4.hl7", "0001_oru_R01.hl7", nv)   # BP systolic and diastolic, values emptied
edit("tests/v2_probe_a40/0000_adt_A04.hl7", "0002_adt_A04.hl7", dob)   # visit with PID-7 emptied
print("probe messages written")
PY
cp "$T"/*.hl7 "$F/"
echo "# NV and DOB probe, $(date +%F), HEAD $(git rev-parse --short HEAD), author template $(shasum -a 256 tools/c2_templates/PPR_PC1.liquid | cut -c1-16)" > "$OUT"
rm -rf /tmp/nd_c1 /tmp/nd_c2
java -jar "$J" "$F" /tmp/nd_c1 "$Z" 2>/dev/null | tail -1 > /dev/null
MSG_DIR=pkgs/v2/nvdobprobe/A OUT_DIR=/tmp/nd_c2 bash scripts/run_convert_c2.sh nvdob A plus "$Z" > /dev/null
for arm in c1 c2; do
  python3 - "/tmp/nd_$arm" "$arm" >> "$OUT" <<'PY'
import json, sys, glob, os
d, arm = sys.argv[1:3]
def cc(x): return ",".join(c.get("code", "") for c in (x or {}).get("coding", [])) or "-"
for fp in sorted(glob.glob(os.path.join(d, "**", "*.json"), recursive=True)):
    if fp.endswith("r_steps.json"): continue
    o = json.load(open(fp)); f = os.path.basename(fp)[:16]
    if isinstance(o, dict) and "FhirResource" in o: o = o["FhirResource"]; o = json.loads(o) if isinstance(o, str) else o
    obs = [e["resource"] for e in o.get("entry", []) if e["resource"]["resourceType"] == "Observation"]
    for r in obs:
        val = {k: v for k, v in r.items() if k.startswith("value")} or "NO VALUE"
        comps = [(cc(c.get("code")), {k: v for k, v in c.items() if k.startswith("value")} or "NO VALUE") for c in r.get("component", [])]
        print(f"{arm} {f:16} Observation code={cc(r.get('code'))} status={r.get('status')} value={val} components={comps or '-'}")
    if f.startswith("0000") or f.startswith("0001"):
        if not obs: print(f"{arm} {f:16} NO Observation")
    for e in o.get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "Patient": print(f"{arm} {f:16} Patient birthDate={r.get('birthDate', 'ABSENT')}")
PY
done
rm -rf pkgs/v2/nvdobprobe /tmp/c2_work_plus_nvdob_A
cat "$OUT"
