#!/usr/bin/env python3
"""Checklist item 2 in self-proving form (injector-spec section 2): re-derive the clean stream from the DEFECTIVE stream plus the manifest and
compare byte for byte with the clean source for every touched folder. Edits are reversed in manifest order (before <- after on the first
matching line); moved files are moved back; added files are deleted. Prints counts and RESULT PASS/FAIL.
Usage: python3 scripts/invert_injection.py SRC_ARM_DIR OUT_DIR"""
import csv, json, os, re, sys, glob, collections
src, out = sys.argv[1:3]
run = json.load(open(os.path.join(out, "run.json"))); rows = list(csv.DictReader(open(os.path.join(out, "manifest.csv"))))
def read(f): return open(f, encoding="utf-8", newline="").read()
def segs(s): return [p for p in re.split(r"\r\n|\r|\n", s) if p]
def field(line, i):
    fl = line.split("|"); return fl[i] if len(fl) > i else ""
def set_field(line, i, v):
    fl = line.split("|")
    while len(fl) <= i: fl.append("")
    fl[i] = v; return "|".join(fl)
# reconstructed defective tree in memory: path -> text
tree = {}
for d in run["touched_folders"]:
    for f in glob.glob(os.path.join(out, d, "*.hl7")): tree[os.path.relpath(f, out)] = read(f)
# reverse adds and moves first (they are recorded with paths relative to out / src)
for r in rows:
    if r["op"] == "add": tree.pop(r["after"], None)
for r in rows:
    if r["op"] == "move":
        tree[r["before"]] = tree.pop(r["after"])
# "zone" rows (TZb) record no byte change: the wrong zone was applied at conversion, so inversion is the identity for them
zone_rows = sum(1 for r in rows if r["op"] == "zone")
# reverse edits in file order
by_file = collections.defaultdict(list)
for r in rows:
    if r["op"] == "edit": by_file[r["file"]].append(r)
bad = 0
for f, rs in by_file.items():
    L = segs(tree[f]); p = 0
    for r in rs:
        i = int(r["field"]); hit = None
        for j in range(p, len(L)):
            if L[j].startswith(r["segment"] + "|") and field(L[j], i) == r["after"]: hit = j; break
        if hit is None: bad += 1; continue
        L[hit] = set_field(L[hit], i, r["before"]); p = hit
    tree[f] = "\r".join(L) + "\r"
# compare with the clean source, folder by folder
n = eq = 0; diffs = []
for d in run["touched_folders"]:
    src_files = {os.path.relpath(f, src): read(f) for f in glob.glob(os.path.join(src, d, "*.hl7"))}
    rec_files = {k: v for k, v in tree.items() if k.startswith(d + os.sep) or k.startswith(d + "/")}
    for k in sorted(set(src_files) | set(rec_files)):
        n += 1
        if src_files.get(k) == rec_files.get(k): eq += 1
        else: diffs.append(k)
print(f"touched folders {len(run['touched_folders'])}; manifest rows {len(rows)}; unmatched edits {bad}; files compared {n}; byte-identical {eq}; differing {n - eq}")
if diffs[:5]: print("first differing:", diffs[:5])
print("RESULT:", "PASS" if bad == 0 and n == eq else "FAIL")
