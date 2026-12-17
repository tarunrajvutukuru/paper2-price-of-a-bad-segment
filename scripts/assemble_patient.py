#!/usr/bin/env python3
"""Stages 0, 4b, 4c and 4d for one patient folder of converted message bundles -> one tagged bundle per delivered identity.

Stage 0, identity resolution (join rule, PROTOCOL.md "Stage 4d join rule", 2026-12-12): every Patient the converter delivered is
kept. Identity groups are formed by identifier-value equality (including identifiers the converter wrote from MRG-1, use "old")
and by Patient.link of type "replaces" (an applied A40). Nothing else links two records: no name, no DOB, no folder name. One
assembled bundle is written per group, named by the group's primary identifier (first non-"old" MR value); retired Patients
(the target of a "replaces" link) are counted and not written. A split (two MRNs, no A40) therefore yields two bundles and two
scored patients; a wrongful merge yields one bundle carrying both identifiers.
Encounters produced twice for the same visit number (ADT and ORU carry the same PV1) are merged by identifier within a group.
Stage 4b rule 1: BP panel assembly (normalize_bp). Rule 2: encounter-type code-system repair from the source messages'
PV1-4.3 identifier keyed by visit number (receiver policy). Stage 4c: profile tagging (tag_profiles).
Stage 4d: clean side channel; the Synthea source index is looked up for EVERY identifier value in the group and for nothing
else (no fallback to the folder name or the source id); a miss is counted (side_channel_source_missing).
Usage: python3 scripts/assemble_patient.py MSG_DIR CONVERTED_DIR OUT_BUNDLE.json [STAGE0_OUT.json|-] [SRC_INDEX.json]
  OUT_BUNDLE.json names the directory and the extension; each group is written as <dir>/<primary>.json (same for STAGE0_OUT).
  Prints one diagnostic line (JSON) per group.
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

_IDX = {}
def load_index(path):
    if path not in _IDX: _IDX[path] = json.load(open(path))
    return _IDX[path]

def mr_values(p):
    out = []
    for i in p.get("identifier", []):
        v = i.get("value")
        if not v: continue
        typ = [c.get("code") for c in i.get("type", {}).get("coding", [])]
        if "MR" in typ or not typ: out.append((v, i.get("use") == "old"))
    return out

def main(msg_dir, conv_dir, out, stage0_out=None, src_dir=None):
    folder = os.path.basename(os.path.normpath(msg_dir)); out_dir = os.path.dirname(out) or "."
    st0_dir = (os.path.dirname(stage0_out) or ".") if stage0_out else None
    base = {"folder": folder, "messages": len(glob.glob(os.path.join(msg_dir, "*.hl7"))), "converted": 0,
            "convert_errors": len(glob.glob(os.path.join(conv_dir, "*.error.txt")))}
    # pass 1: every delivered Patient, union-find over identifier values and replaces-links
    parent = {}
    def find(x):
        while parent.setdefault(x, x) != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b): parent[find(a)] = find(b)
    bundles = []; pat_by_id = {}; retired = set()
    for f in sorted(glob.glob(os.path.join(conv_dir, "*.json"))):
        b = json.load(open(f)); base["converted"] += 1; bundles.append(b)
        for e in b.get("entry", []):
            r = e["resource"]
            if r["resourceType"] != "Patient": continue
            pat_by_id[r["id"]] = r; find(r["id"])
            for v, old in mr_values(r): union(r["id"], "id:" + v)
            for l in r.get("link", []):
                ref = (l.get("other") or {}).get("reference", "")
                if l.get("type") == "replaces" and ref:
                    other = ref.split("/")[-1].split(":")[-1]; union(r["id"], other); retired.add(other)
    groups = {}
    for pid in pat_by_id: groups.setdefault(find(pid), []).append(pid)
    if not groups:
        json.dump({"resourceType": "Bundle", "type": "collection", "entry": []}, open(out, "w")); print(json.dumps({**base, "groups": 0})); return
    for root, pids in groups.items():
        diag = dict(base); diag.update({"dropped_identity": 0, "patients_in_group": len(pids), "patients_retired": len([p for p in pids if p in retired]),
                                        "encounters_in": 0, "encounters_merged": 0, "organizations_collapsed": 0, "bp_panels": 0, "bp_unpaired": 0, "enc_type_repaired": 0})
        live = [pat_by_id[p] for p in pids if p not in retired] or [pat_by_id[p] for p in pids]
        patient = json.loads(json.dumps(live[0]))
        # identifier set of the group: primary (non-old) values first, then old; de-duplicated, order stable
        vals = []
        for p in live + [pat_by_id[p] for p in pids if p in retired]:
            for v, old in mr_values(p):
                if v not in [x for x, _ in vals]: vals.append((v, old))
        vals.sort(key=lambda x: x[1]); primary = vals[0][0] if vals else patient["id"]
        diag["identifiers"] = [v for v, _ in vals]; diag["primary"] = primary
        # the kept Patient carries every identifier of the group, primary first
        have = {i.get("value") for i in patient.get("identifier", [])}
        for v, old in vals:
            if v not in have: patient.setdefault("identifier", []).append({"use": "old" if old else "usual", "type": {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/v2-0203", "code": "MR"}]}, "value": v})
        patient["identifier"].sort(key=lambda i: i.get("value") != primary)
        patient.pop("link", None)
        # entries of this group: every bundle whose Patient(s) fall in the group
        entries = []
        for b in bundles:
            bp = [e["resource"]["id"] for e in b.get("entry", []) if e["resource"]["resourceType"] == "Patient"]
            if not bp or find(bp[0]) != root: continue
            for e in b.get("entry", []):
                if e["resource"]["resourceType"] == "Patient": continue
                entries.append(e)
        s = json.dumps(entries); s = re.sub(r'"Patient/[^"]+"', f'"Patient/{patient["id"]}"', s); entries = json.loads(s)
        by_visit = {}; enc_map = {}; kept = []; orgs_seen = set()
        for e in entries:
            r = e["resource"]
            if r["resourceType"] == "Encounter":
                diag["encounters_in"] += 1
                vis = next((i.get("value") for i in r.get("identifier", []) if i.get("value")), None)
                if vis and vis in by_visit:
                    enc_map[r["id"]] = by_visit[vis]; diag["encounters_merged"] += 1; continue
                if vis: by_visit[vis] = r["id"]
            if r["resourceType"] == "Organization":  # one Organization per message from the converter, identical apart from its per-message meta; keep the first per id (2026-12-15)
                if r["id"] in orgs_seen: diag["organizations_collapsed"] += 1; continue
                orgs_seen.add(r["id"])
            kept.append(e)
        s = json.dumps(kept)
        for old, new in enc_map.items(): s = s.replace(f'"Encounter/{old}"', f'"Encounter/{new}"')
        kept = json.loads(s)
        gout = os.path.join(out_dir, primary + ".json")
        if stage0_out:
            json.dump({"resourceType": "Bundle", "type": "collection", "entry": [{"fullUrl": "urn:uuid:" + patient["id"], "resource": patient}] + json.loads(json.dumps(kept))}, open(os.path.join(st0_dir, primary + ".json"), "w"))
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
        # stage 4b rule 3 (receiver convention, 2026-12-13; PROTOCOL.md "Stage 4b rule 3"): a problem-list Condition delivered with a clinical
        # status (PRB-14) in the context of a visit (Condition.encounter set by the converter from the message's PV1) also carries the
        # encounter-diagnosis category. Added, never replaced; status, verification, onset and code untouched; counted; inverse removes it.
        diag["rule3_applied"] = 0
        # NO_RULE3=1 (structural row "native chronic-diagnosis", 2026-12-17): rule 3 skipped, nothing else changes; unset by default
        for e in ([] if os.environ.get("NO_RULE3") == "1" else kept):
            r = e["resource"]
            if r["resourceType"] != "Condition": continue
            cats = [c.get("code") for cat in r.get("category", []) for c in cat.get("coding", [])]
            if "problem-list-item" in cats and "encounter-diagnosis" not in cats and r.get("clinicalStatus") and r.get("encounter"):
                r.setdefault("category", []).append({"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-category", "code": "encounter-diagnosis", "display": "Encounter Diagnosis"}]})
                diag["rule3_applied"] += 1
        bundle = {"resourceType": "Bundle", "type": "collection", "entry": [{"fullUrl": "urn:uuid:" + patient["id"], "resource": patient}] + kept}
        # stage 4d: side channel, keyed on the delivered identifier values only
        if src_dir:
            import side_channel
            idx = load_index(src_dir) if src_dir.endswith(".json") else None
            diag["side_channel_added"] = 0; diag["side_channel_by_type"] = {}; diag["side_channel_encounter_refs_dropped"] = 0; diag["side_channel_source_missing"] = 0; diag["side_channel_sources"] = 0
            for v, _ in vals:
                srcp = idx.get(v) if idx is not None else None
                if not srcp: diag["side_channel_source_missing"] += 1; continue
                d2 = {}
                bundle = side_channel.apply(bundle, json.load(open(srcp)), d2); diag["side_channel_sources"] += 1
                diag["side_channel_added"] += d2.get("side_channel_added", 0); diag["side_channel_encounter_refs_dropped"] += d2.get("side_channel_encounter_refs_dropped", 0)
                for k, n in d2.get("side_channel_by_type", {}).items(): diag["side_channel_by_type"][k] = diag["side_channel_by_type"].get(k, 0) + n
        import tempfile, io, contextlib, collections
        tmp = os.path.join(tempfile.gettempdir(), f"p2_assemble_{primary}.json"); json.dump(bundle, open(tmp, "w"))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): normalize_bp.main(tmp, gout)
        line = buf.getvalue()
        try:
            diag["bp_panels"] = int(line.split("panels=")[1].split()[0]); diag["bp_unpaired"] = int(line.split("unpaired_readings=")[1].split()[0])
        except Exception: pass
        os.remove(tmp)
        b = json.load(open(gout)); tag_profiles.tag_bundle(b, collections.Counter()); json.dump(b, open(gout, "w"))
        print(json.dumps(diag))
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None, sys.argv[5] if len(sys.argv) > 5 else None)
