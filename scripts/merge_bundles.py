#!/usr/bin/env python3
"""Merge several converted message bundles for one patient into one collection bundle, keeping one Patient.
Usage: python3 scripts/merge_bundles.py OUT.json IN1.json IN2.json ...
Patient resources after the first are dropped and references to them rewritten to the first Patient's id."""
import json, sys
def main(out, ins):
    entries, pat_id, drop_ids = [], None, set()
    for f in ins:
        b = json.load(open(f))
        for e in b.get("entry", []):
            r = e["resource"]
            if r.get("resourceType") == "Patient":
                if pat_id is None: pat_id = r["id"]; entries.append(e)
                else: drop_ids.add(r["id"])
            else: entries.append(e)
    s = json.dumps({"resourceType": "Bundle", "type": "collection", "entry": entries})
    for d in drop_ids: s = s.replace(f"Patient/{d}", f"Patient/{pat_id}")
    open(out, "w").write(s); print(f"merged {len(ins)} bundles -> {out} ({len(entries)} entries, patient {pat_id})")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2:])
