#!/usr/bin/env python3
"""Co-occurrence stream (registry rows CO-20-*; injector spec section 5): the first class applied to the clean stream, then the second class
applied to the first-edited stream, both at the given severity and seed, as two calls of scripts/inject.py. Sampling frames are the clean
stream for both classes (the second class's eligibility is unchanged by the first for the pairs the spec allows), so the draws are
independent; application order is for inversion only (identity classes last, so the merged manifest reverses moves before edits). Output is one stream
directory in inject.py's layout: every message of every touched folder, one manifest (MRG rows then CS rows; scripts/invert_injection.py
reverses adds and moves before edits, so one pass inverts the chain), run.json with the union of touched folders. The union is the
identity-group closure: a CS folder's group is larger only when that folder is a merge partner, and then MRG lists it.
Usage: python3 scripts/inject_cooccurrence.py --src SRC --out OUT --severity 0.20 --seed 2"""
import argparse, subprocess, sys, os, glob, json, csv, shutil
ap = argparse.ArgumentParser(); ap.add_argument("--src", required=True); ap.add_argument("--out", required=True); ap.add_argument("--severity", type=float, required=True); ap.add_argument("--seed", type=int, required=True); ap.add_argument("--first", default="CS"); ap.add_argument("--second", default="MRG")
a = ap.parse_args(); here = os.path.dirname(os.path.abspath(__file__)); inj = os.path.join(here, "inject.py")
cs_out = a.out + "_first"; full = a.out + "_full"
for d in (cs_out, full, a.out):
    if os.path.isdir(d): shutil.rmtree(d)
# stage 1: the first class on the clean stream
r1 = subprocess.run([sys.executable, inj, "--src", a.src, "--out", cs_out, "--cls", a.first, "--severity", str(a.severity), "--seed", str(a.seed)], capture_output=True, text=True, check=True)
cs_run = json.load(open(os.path.join(cs_out, "run.json"))); cs_touched = set(cs_run["touched_folders"])
# the CS-edited stream in full: file-level symlinks (untouched folders from the clean stream, touched folders from stage 1)
os.makedirs(full)
for d in sorted(os.listdir(a.src)):
    if not os.path.isdir(os.path.join(a.src, d)): continue
    srcd = os.path.join(cs_out, d) if d in cs_touched else os.path.join(a.src, d); os.makedirs(os.path.join(full, d))
    for f in glob.glob(os.path.join(srcd, "*.hl7")): os.symlink(os.path.abspath(f), os.path.join(full, d, os.path.basename(f)))
# stage 2: the second class on the first-edited stream (same seed; independent draws, both against the clean stream as the frame)
r2 = subprocess.run([sys.executable, inj, "--src", full, "--out", a.out, "--cls", a.second, "--severity", str(a.severity), "--seed", str(a.seed)], capture_output=True, text=True, check=True)
mrg_run = json.load(open(os.path.join(a.out, "run.json"))); mrg_touched = set(mrg_run["touched_folders"])
# first-class folders the second class did not touch: copied into the output as written by stage 1
copied = 0
for d in sorted(cs_touched - mrg_touched):
    shutil.copytree(os.path.join(cs_out, d), os.path.join(a.out, d)); copied += 1
# one manifest: second-class rows first, then first-class rows; the first class keeps clean-stream-relative paths, which the full tree preserves
rows = list(csv.DictReader(open(os.path.join(a.out, "manifest.csv")))) + list(csv.DictReader(open(os.path.join(cs_out, "manifest.csv"))))
with open(os.path.join(a.out, "manifest.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["file", "op", "segment", "field", "before", "after", "cls", "seed"]); w.writeheader(); w.writerows(rows)
touched = sorted(cs_touched | mrg_touched)
run = {"cls": "CO", "severity": a.severity, "seed": a.seed, "year": cs_run["year"], "src": a.src, "zone": "America/New_York", "zone_right": "America/New_York",
       "units": {a.first: cs_run["units"], a.second: mrg_run["units"]}, "manifest_rows": len(rows), "touched_folders": touched, "touched_count": len(touched),
       "stages": [a.first, a.second], "cs_only_folders_copied": copied}
json.dump(run, open(os.path.join(a.out, "run.json"), "w"), indent=1)
shutil.rmtree(full); shutil.rmtree(cs_out)
print(json.dumps({k: v for k, v in run.items() if k != "touched_folders"}))
