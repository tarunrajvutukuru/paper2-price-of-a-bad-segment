#!/usr/bin/env python3
"""Print Encounter.type codings (system, code, display) for each bundle given."""
import json, sys, os
for p in sys.argv[1:]:
    b = json.load(open(p))
    for e in b.get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "Encounter":
            print(os.path.basename(p), "type:", [(c.get("system"), c.get("code"), c.get("display")) for t in r.get("type", []) for c in t.get("coding", [])] or "none", "| text:", [t.get("text") for t in r.get("type", [])])
