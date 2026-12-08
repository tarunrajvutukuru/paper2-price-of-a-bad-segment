#!/usr/bin/env python3
"""Print every named definition the engine evaluated for a patient from `fqm-execution detailed` output.
Usage: python3 scripts/inspect_detailed.py DETAILED.json [LibraryNameFilter]
Handles the top-level list or dict shape. For list values prints the count; for scalars the value."""
import json, sys
d = json.load(open(sys.argv[1])); flt = sys.argv[2] if len(sys.argv) > 2 else None
def summarize(v):
    if isinstance(v, list): return f"list[{len(v)}]"
    if isinstance(v, dict): return "object(" + ",".join(list(v)[:4]) + ")"
    return repr(v)
def walk(o, seen):
    if isinstance(o, dict):
        if "statementResults" in o:
            pid = o.get("patientId") or o.get("patient") or ""
            for s in o["statementResults"]:
                lib, name = s.get("libraryName", "?"), s.get("statementName", "?")
                if flt and flt not in lib: continue
                key = (pid, lib, name)
                if key in seen: continue
                seen.add(key)
                print(f"{lib} :: {name} = raw {summarize(s.get('raw'))} | final {summarize(s.get('final'))} | relevance {s.get('relevance')}")
        for v in o.values(): walk(v, seen)
    elif isinstance(o, list):
        for v in o: walk(v, seen)
walk(d, set())
