#!/usr/bin/env python3
"""Canonical form of an assembled bundle for cross-conversion comparison (stage 6 subset-equals-full check).
The LinuxForHealth converter mints a new resource id (<nanoseconds>.<uuid>) and writes the conversion time
(Bundle.meta.lastUpdated; the process-timestamp meta extension) on every run, so two conversions of the same
message are never byte-identical. This canonical form (1) replaces every converter id, wherever it appears
(id, fullUrl, reference), with a token numbered by first appearance, so cross-references stay comparable,
(2) drops Bundle.meta.lastUpdated and the process-timestamp extension, (3) sorts keys. Nothing else is touched.
Usage: python3 scripts/canon_bundle.py BUNDLE.json  -> prints sha256 of the canonical form (or: --dump for the text)."""
import json, re, sys, hashlib
ID = re.compile(r"\d{16,19}\.[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
TS = "http://ibm.com/fhir/cdm/StructureDefinition/process-timestamp"
def canon(obj, ids):
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "meta" and isinstance(v, dict):
                v = {kk: vv for kk, vv in v.items() if kk != "lastUpdated"}
                if "extension" in v: v["extension"] = [e for e in v["extension"] if e.get("url") != TS]
            out[k] = canon(v, ids)
        return out
    if isinstance(obj, list): return [canon(x, ids) for x in obj]
    if isinstance(obj, str): return ID.sub(lambda m: ids.setdefault(m.group(0), f"CID{len(ids)}"), obj)
    return obj
def panels(b):
    # rule 1 panel ids are uuid5("bp/<systolic id>/<diastolic id>") over converter ids, so they change with them; rebuild them from the masked member ids
    m = {}
    for e in b.get("entry", []):
        r = e.get("resource", {})
        if r.get("resourceType") == "Observation" and any(c.get("code") == "85354-9" for c in r.get("code", {}).get("coding", [])) and r.get("hasMember"):
            m[r["id"]] = "BP/" + "/".join(h.get("reference", "") for h in r["hasMember"])
    return m
def canon_text(path):
    b = canon(json.load(open(path)), {}); s = json.dumps(b, sort_keys=True, separators=(",", ":"))
    for old, new in panels(b).items(): s = s.replace(old, new)
    return s
if __name__ == "__main__":
    t = canon_text(sys.argv[1]); print(t if "--dump" in sys.argv else hashlib.sha256(t.encode()).hexdigest())
