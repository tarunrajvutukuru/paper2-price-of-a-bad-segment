#!/usr/bin/env python3
"""Acceptance item 1: identical-path control. Two runs of the full chain (determinism check: same code, same input) on the same input (generate, convert, assemble)
must agree (a) on per-patient population membership (checked separately with scripts/compare_arms.py) and (b) bundle by bundle in a
canonical form that strips only what the converter generates per run: resource ids, references to them, fullUrls, and the
process-timestamp extension. Everything else (identifiers, codes, systems, times, values, profiles, structure) must be identical.
Usage: python3 scripts/check_identical_path.py ASM_DIR_1 ASM_DIR_2"""
import json, sys, glob, os, re
a, b = sys.argv[1], sys.argv[2]
PT = "http://ibm.com/fhir/cdm/StructureDefinition/process-timestamp"
def scrub(x):
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            if k in ("id", "fullUrl"): continue
            if k == "reference" and isinstance(v, str) and "/" in v: out[k] = v.split("/")[0] + "/<id>"; continue
            if k == "extension" and isinstance(v, list): v = [e for e in v if e.get("url") != PT]
            out[k] = scrub(v)
        return out
    if isinstance(x, list): return [scrub(v) for v in x]
    return x
def canon(fp):
    bd = json.load(open(fp))
    # entry order is converter/message order; sort entries by their canonical text so order carries no weight
    ents = sorted(json.dumps(scrub(e), sort_keys=True) for e in bd.get("entry", []))
    return "\n".join(ents)
n = eq = 0; bad = []
for fp in sorted(glob.glob(os.path.join(a, "*.json"))):
    m = os.path.basename(fp); fq = os.path.join(b, m)
    if not os.path.exists(fq): bad.append((m, "missing in run 2")); continue
    n += 1
    if canon(fp) == canon(fq): eq += 1
    else: bad.append((m, "differs"))
extra = len(set(os.listdir(b)) - set(os.listdir(a)))
print(f"bundles compared {n}; identical in canonical form {eq}; differing {n-eq}; only in run 2 {extra}")
print("RESULT:", "PASS" if n == eq and not bad and extra == 0 else "FAIL")
for x in bad[:10]: print("  ", x)
