#!/usr/bin/env python3
"""Acceptance item 4: invertibility of stage 4b and 4c. For every patient: take the assembled bundle, (i) delete every panel that
rule 1 created (code 85354-9, hasMember of two retained Observations, id = uuid5('bp/<sys id>/<dia id>')), (ii) delete meta.profile
everywhere (4c; the converter emits none), (iii) delete Encounter.type coding systems that rule 2 set (the converter never sets a
system on PV1-4, verified at 1.0.19); compare, as canonical JSON, with the stage-0 bundle written by assemble_patient.py.
Expectation: equal for every patient. Usage: python3 scripts/invert_normalization.py ASM_DIR STAGE0_DIR"""
import json, sys, glob, os, uuid
sys.path.insert(0, os.path.dirname(__file__)); import side_channel
asm, st0 = sys.argv[1], sys.argv[2]
def canon(b): return json.dumps(b, sort_keys=True)
n = eq = 0; bad = []; panels = 0
for fp in sorted(glob.glob(os.path.join(asm, "*.json"))):
    mrn = os.path.basename(fp)[:-5]; sp = os.path.join(st0, mrn + ".json")
    if not os.path.exists(sp): bad.append((mrn, "no stage0")); continue
    b = side_channel.strip(json.load(open(fp))); out = []  # (iv) delete what stage 4d added
    for e in b["entry"]:
        r = e["resource"]
        if r["resourceType"] == "Observation" and (r.get("code", {}).get("coding") or [{}])[0].get("code") == "85354-9" and r.get("hasMember"):
            ids = [m["reference"].split("/")[-1] for m in r["hasMember"]]
            if len(ids) == 2 and r["id"] == str(uuid.uuid5(uuid.NAMESPACE_URL, "bp/" + ids[0] + "/" + ids[1])): panels += 1; continue
        r.get("meta", {}).pop("profile", None)
        if r.get("meta") == {}: r.pop("meta")
        if r["resourceType"] == "Encounter":
            for t in r.get("type", []):
                for c in t.get("coding", []): c.pop("system", None)
        if r["resourceType"] == "Condition":  # (v) rule 3: the converter never writes both categories; drop encounter-diagnosis where problem-list-item is present
            cats = r.get("category", [])
            if any(c.get("code") == "problem-list-item" for cat in cats for c in cat.get("coding", [])):
                r["category"] = [cat for cat in cats if not any(c.get("code") == "encounter-diagnosis" for c in cat.get("coding", []))]
        out.append(e)
    b["entry"] = out; n += 1
    if canon(b) == canon(json.load(open(sp))): eq += 1
    else: bad.append((mrn, "differs"))
print(f"patients {n}; panels removed {panels}; inverse equals stage 0: {eq}; differing: {n-eq}")
print("RESULT:", "PASS" if n == eq and not bad else "FAIL")
for x in bad[:10]: print("  ", x)
