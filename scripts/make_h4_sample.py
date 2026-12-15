#!/usr/bin/env python3
"""H4 sample ids (PROTOCOL.md, H4 validation design; run after the grid's 20% seed-2 streams exist and BEFORE any validation run):
300 defective bundles per class from the touched identity-group closure of <CLS>20s2 (pkgs/v2asm/inj_<CLS>20s2/new), seed 20261208;
OBX classes (NV, CS) stratified 150 per measure from that measure's IPP subset. Writes protocol/registry-h4-sample.csv (class, id, stratum).
Usage: python3 scripts/make_h4_sample.py"""
import os, glob, random, csv
CLASSES = ["NV", "CS", "TZb", "DOB", "MRG", "SPL"]; N = 300; rng = random.Random(20261208); rows = []
ipp = {"cms165": set(open("results/raw/direct_ipp_ids.txt").read().split()), "cms122": set(open("results/raw/direct_cms122_ipp_ids.txt").read().split())}
for cls in CLASSES:
    ids = sorted(os.path.basename(f)[:-5] for f in glob.glob(f"pkgs/v2asm/inj_{cls}20s2/new/*.json"))
    if not ids: raise SystemExit(f"no bundles for {cls}20s2: run the grid first")
    if cls in ("NV", "CS"):
        for m in ("cms165", "cms122"):
            pool = [i for i in ids if i in ipp[m]]; pick = rng.sample(pool, min(N // 2, len(pool)))
            rows += [(cls, i, m) for i in sorted(pick)]
    else:
        pick = rng.sample(ids, min(N, len(ids))); rows += [(cls, i, "all") for i in sorted(pick)]
with open("protocol/registry-h4-sample.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["class", "patient_id", "stratum"]); w.writerows(rows)
print(f"H4 sample: {len(rows)} ids across {len(CLASSES)} classes written to protocol/registry-h4-sample.csv")
