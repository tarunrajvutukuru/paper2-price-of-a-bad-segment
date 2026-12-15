#!/usr/bin/env python3
"""H4 differential detectability: a defective bundle is caught at a level when it carries at least one error (severity error or fatal) that
its clean counterpart does not, issue kinds compared by message text and element path with converter-minted ids masked. Warnings reported,
not counted. Inputs: two validator outputs (Bundle of OperationOutcome, one per file, file order = sorted file names) over the same patient ids.
Usage: python3 scripts/h4_differential.py CLEAN_DIR CLEAN_OUT.json DEFECT_DIR DEFECT_OUT.json LABEL -> prints a summary; writes results/h4_<LABEL>.json"""
import json, sys, os, glob, re, collections
cdir, cout, ddir, dout, label = sys.argv[1:6]
ID = re.compile(r"\d{16,19}\.[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
def kinds(out_path, dir_path):
    files = sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(dir_path, "*.json"))); o = json.load(open(out_path))
    entries = o.get("entry", [o]); assert len(entries) == len(files), f"{len(entries)} outcomes for {len(files)} files"
    res = {}
    for pid, e in zip(files, entries):
        errs = set(); warns = 0
        for i in e.get("resource", e).get("issue", []):
            sev = i.get("severity"); txt = ID.sub("ID", i.get("details", {}).get("text", "")); path = ID.sub("ID", (i.get("expression") or [""])[0]); path = re.sub(r"\[\d+\]", "[n]", path)
            if sev in ("error", "fatal"): errs.add((txt[:160], path[:120]))
            elif sev == "warning": warns += 1
        res[pid] = (errs, warns)
    return res
C, D = kinds(cout, cdir), kinds(dout, ddir); ids = sorted(set(C) & set(D)); caught = []; added = collections.Counter()
for pid in ids:
    new = D[pid][0] - C[pid][0]
    if new: caught.append(pid); [added.__setitem__(k[0], added[k[0]] + 1) for k in new]
summary = {"label": label, "patients": len(ids), "caught": len(caught), "share_caught": round(len(caught) / len(ids), 4) if ids else None,
           "warnings_clean": sum(v[1] for v in C.values()), "warnings_defective": sum(v[1] for v in D.values()), "added_error_kinds": added.most_common(15), "caught_ids": caught}
os.makedirs("results", exist_ok=True); json.dump(summary, open(f"results/h4_{label}.json", "w"), indent=1)
print(f"H4 {label}: patients {len(ids)}; caught {len(caught)} ({summary['share_caught']}); added error kinds: {len(added)}")
for k, v in added.most_common(5): print("   ", v, k[:120])
