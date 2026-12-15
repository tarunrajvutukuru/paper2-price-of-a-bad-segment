#!/usr/bin/env python3
"""Split validator error kinds by origin: present in the raw per-message converter output (converter-origin) or only in the assembled bundle
(assembler- or side-channel-origin). Usage: python3 scripts/validator_error_origins.py RAW_OUT.json ASM_OUT.json OUT_MD
RAW_OUT: validator output over the converter's per-message bundles; ASM_OUT: over the assembled bundles of the same patients; same level."""
import json, re, sys, collections
raw_p, asm_p, out = sys.argv[1:4]
def kinds(p):
    c = collections.Counter()
    o = json.load(open(p)); entries = o.get("entry", [o])
    for e in entries:
        r = e.get("resource", e)
        for i in r.get("issue", []):
            if i.get("severity") in ("error", "fatal"):
                txt = i.get("details", {}).get("text", "")
                txt = re.sub(r"\d{16,19}\.[0-9a-f-]{36}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "ID", txt)
                txt = re.sub(r"\[\d+\]", "[n]", txt); txt = re.sub(r"Entry \d+", "Entry n", txt)
                c[txt[:140]] += 1
    return c
raw, asm = kinds(raw_p), kinds(asm_p)
rows = []
for k in sorted(set(raw) | set(asm), key=lambda k: -asm.get(k, 0)):
    origin = "converter" if k in raw else "assembly or side channel"
    rows.append(f"| {origin} | {raw.get(k, 0)} | {asm.get(k, 0)} | {k.replace('|', '/')} |")
md = ["# Validator error kinds by origin", "", f"raw (per-message converter output): {sum(raw.values())} errors, {len(raw)} kinds; assembled: {sum(asm.values())} errors, {len(asm)} kinds", "",
      "| origin | count in raw | count in assembled | error kind (ids masked) |", "|---|---|---|---|"] + rows
open(out, "w").write("\n".join(md) + "\n")
print(f"converter-origin kinds: {sum(1 for k in asm if k in raw)}; assembly-origin kinds: {sum(1 for k in asm if k not in raw)}")
for k in asm:
    if k not in raw: print("  ASSEMBLY:", asm[k], k[:110])
