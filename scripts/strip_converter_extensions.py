#!/usr/bin/env python3
"""Test helper (H4 origin attribution): copy a bundle directory with the converter's ibm.com/fhir/cdm meta extensions removed from every
resource, nothing else changed. If the "unable to find a profile match" errors disappear on revalidation, they were derived from those
extensions (converter-origin), not from the receiver. Usage: python3 scripts/strip_converter_extensions.py IN_DIR OUT_DIR [--absolute-fullurls]"""
import json, sys, os, glob
src, dst = sys.argv[1:3]; os.makedirs(dst, exist_ok=True); n = 0
for f in glob.glob(os.path.join(src, "*.json")):
    b = json.load(open(f))
    for e in b.get("entry", []):
        m = e.get("resource", {}).get("meta", {})
        if "extension" in m:
            keep = [x for x in m["extension"] if not x.get("url", "").startswith("http://ibm.com/fhir/cdm/")]; n += len(m["extension"]) - len(keep)
            if keep: m["extension"] = keep
            else: m.pop("extension")
            if not m: e["resource"].pop("meta", None)
        if "--absolute-fullurls" in sys.argv and e.get("fullUrl", "").count("/") == 1 and not e["fullUrl"].startswith("urn:"):
            e["fullUrl"] = "http://example.org/fhir/" + e["fullUrl"]   # second variant: the converter's relative fullUrls made absolute, references untouched
    json.dump(b, open(os.path.join(dst, os.path.basename(f)), "w"))
print(f"removed {n} converter extensions from {len(glob.glob(os.path.join(src, '*.json')))} bundles into {dst}")
