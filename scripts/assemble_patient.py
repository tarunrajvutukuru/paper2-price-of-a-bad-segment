#!/usr/bin/env python3
"""Stages 0, 4b and 4c for one patient folder of converted message bundles -> one tagged patient bundle for the engine.

Stage 0, identity resolution: all message bundles in the folder belong to one MRN (the generator wrote them there); a later
injector may change PID-3, and then a bundle whose Patient identifier does not match the folder's MRN is DROPPED and counted
("dropped before conversion" in the protocol's outcome list; here it is applied after conversion, same effect, declared).
Encounters produced twice for the same visit number (ADT and ORU carry the same PV1) are merged by identifier: the first
Encounter is kept, references to the others are rewritten (representation repair: one visit = one Encounter).
Stage 4b rule 1: BP panel assembly (normalize_bp). Rule 2: encounter-type code-system repair, using the source messages'
PV1-4.3 identifier (SCT -> http://snomed.info/sct, CPT -> http://www.ama-assn.org/go/cpt) keyed by visit number.
Stage 4c: profile tagging (tag_profiles).
Usage: python3 scripts/assemble_patient.py MSG_DIR CONVERTED_DIR OUT_BUNDLE.json  -> prints one diagnostic line (JSON)
"""
import json, os, sys, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from normalize_bp import LOINC  # noqa
import normalize_bp, tag_profiles
SYS = {"SCT": "http://snomed.info/sct", "CPT": "http://www.ama-assn.org/go/cpt", "LN": "http://loinc.org", "I10": "http://hl7.org/fhir/sid/icd-10-cm"}

def pv14_systems(msg_dir):
    """visit number -> (code, system url) from PV1-19 and PV1-4 of the source messages."""
    m = {}
    for f in glob.glob(os.path.join(msg_dir, "*.hl7")):
        for line in re.split(r"\r\n|\r|\n", open(f, encoding="utf-8", newline="").read()):
            if line.startswith("PV1|"):
                fl = line.split("|")
                pv4 = fl[4] if len(fl) > 4 else ""; pv19 = fl[19] if len(fl) > 19 else ""
                if pv4 and pv19:
                    c = pv4.split("^"); visit = pv19.split("^")[0]
                    if len(c) >= 3 and c[2] in SYS: m[visit] = (c[0], SYS[c[2]])
    return m

def main(msg_dir, conv_dir, out, stage0_out=None, src_dir=None):
    mrn = os.path.basename(os.path.normpath(msg_dir))
    diag = {"mrn": mrn, "messages": 0, "converted": 0, "convert_errors": 0, "dropped_identity": 0, "encounters_in": 0, "encounters_merged": 0,
            "bp_panels": 0, "bp_unpaired": 0, "enc_type_repaired": 0}
    diag["messages"] = len(glob.glob(os.path.join(msg_dir, "*.hl7")))
    diag["convert_errors"] = len(glob.glob(os.path.join(conv_dir, "*.error.txt")))
    entries = []; patient = None
    for f in sorted(glob.glob(os.path.join(conv_dir, "*.json"))):
        b = json.load(open(f)); diag["converted"] += 1
        pats = [e["resource"] for e in b.get("entry", []) if e["resource"]["resourceType"] == "Patient"]
        pid_ok = any(i.get("value") == mrn for p in pats for i in p.get("identifier", []))
        if not pid_ok: diag["dropped_identity"] += 1; continue
        for e in b.get("entry", []):
            r = e["resource"]
            if r["resourceType"] == "Patient":
                if patient is None: patient = r
                continue
            entries.append(e)
    if patient is None:
        json.dump({"resourceType": "Bundle", "type": "collection", "entry": []}, open(out, "w")); print(json.dumps(diag)); return
    # rewrite all Patient references to the kept patient
    s = json.dumps(entries)
    import re
    s = re.sub(r'"Patient/[^"]+"', f'"Patient/{patient["id"]}"', s); entries = json.loads(s)
    # encounter dedupe by visit-number identifier
    by_visit = {}; enc_map = {}; kept = []
    for e in entries:
        r = e["resource"]
        if r["resourceType"] == "Encounter":
            diag["encounters_in"] += 1
            vis = next((i.get("value") for i in r.get("identifier", []) if i.get("value")), None)
            if vis and vis in by_visit:
                enc_map[r["id"]] = by_visit[vis]; diag["encounters_merged"] += 1; continue
            if vis: by_visit[vis] = r["id"]
        kept.append(e)
    s = json.dumps(kept)
    for old, new in enc_map.items(): s = s.replace(f'"Encounter/{old}"', f'"Encounter/{new}"')
    kept = json.loads(s)
    if stage0_out:  # stage 0 only (identity, dedupe); before rules 1, 2 and 4c; target of scripts/invert_normalization.py
        json.dump({"resourceType": "Bundle", "type": "collection", "entry": [{"fullUrl": "urn:uuid:" + patient["id"], "resource": patient}] + json.loads(json.dumps(kept))}, open(stage0_out, "w"))
    # rule 2: encounter type system repair from source PV1-4.3
    pv = pv14_systems(msg_dir)
    for e in kept:
        r = e["resource"]
        if r["resourceType"] != "Encounter": continue
        vis = next((i.get("value") for i in r.get("identifier", []) if i.get("value")), None)
        if vis in pv:
            code, system = pv[vis]
            for t in r.get("type", []):
                for c in t.get("coding", []):
                    if c.get("code") == code and not c.get("system"):
                        c["system"] = system; diag["enc_type_repaired"] += 1
    bundle = {"resourceType": "Bundle", "type": "collection", "entry": [{"fullUrl": "urn:uuid:" + patient["id"], "resource": patient}] + kept}
    # stage 4d: clean side channel (option D) from the Synthea source bundle of this MRN; identical in every arm
    if src_dir:
        import glob as _glob, side_channel
        if src_dir.endswith(".json"):  # an index {mrn: path} built once by the runner (scripts/build_src_index.py)
            srcs = [json.load(open(src_dir)).get(mrn)]; srcs = [x for x in srcs if x]
        else: srcs = [f for f in _glob.glob(os.path.join(src_dir, "*.json")) if mrn in os.path.basename(f)]
        if srcs: bundle = side_channel.apply(bundle, json.load(open(srcs[0])), diag)
        else: diag["side_channel_added"] = 0; diag["side_channel_source_missing"] = 1
    # rule 1: BP panel assembly (reuse normalize_bp on an in-memory bundle via temp file)
    import tempfile
    tmp = os.path.join(tempfile.gettempdir(), f"p2_assemble_{mrn}.json"); json.dump(bundle, open(tmp, "w"))
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): normalize_bp.main(tmp, out)
    line = buf.getvalue()
    try:
        diag["bp_panels"] = int(line.split("panels=")[1].split()[0]); diag["bp_unpaired"] = int(line.split("unpaired_readings=")[1].split()[0])
    except Exception: pass
    os.remove(tmp)
    # stage 4c: tags
    import collections
    b = json.load(open(out)); tag_profiles.tag_bundle(b, collections.Counter()); json.dump(b, open(out, "w"))
    print(json.dumps(diag))
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None, sys.argv[5] if len(sys.argv) > 5 else None)
