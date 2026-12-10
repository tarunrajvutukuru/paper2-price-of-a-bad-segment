#!/usr/bin/env python3
"""Index Synthea bundle files by patient id (the 36-char uuid in the file name). Usage: build_src_index.py SRC_DIR OUT_JSON"""
import sys, glob, os, json
idx = {}
for fp in glob.glob(os.path.join(sys.argv[1], "*.json")):
    for part in os.path.basename(fp)[:-5].split("_"):
        if len(part) == 36: idx[part] = os.path.abspath(fp)
json.dump(idx, open(sys.argv[2], "w")); print(len(idx), "patients indexed")
