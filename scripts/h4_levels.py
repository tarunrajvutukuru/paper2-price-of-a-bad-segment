#!/usr/bin/env python3
"""H4 levels by construction (PROTOCOL.md, H4 validation design): write a bundle directory at one profile level.
  r4:     meta.profile removed from every resource (base FHIR R4 4.0.1 only)
  uscore: meta.profile rewritten to the US Core 6.1.0 counterpart of each stage 4c tag (QI-Core profiles map to the US Core profile they derive from)
  qicore: the tags as scored, with version-pinned URLs (|6.0.0) so the validator fetches nothing newer
Usage: python3 scripts/h4_levels.py LEVEL IN_DIR OUT_DIR"""
import json, sys, os, glob
level, src, dst = sys.argv[1:4]; os.makedirs(dst, exist_ok=True)
QI = "http://hl7.org/fhir/us/qicore/StructureDefinition/"; USC = "http://hl7.org/fhir/us/core/StructureDefinition/"
US = {"qicore-patient": "us-core-patient", "qicore-encounter": "us-core-encounter", "qicore-procedure": "us-core-procedure", "qicore-medicationrequest": "us-core-medicationrequest",
      "qicore-coverage": "us-core-coverage", "qicore-servicerequest": "us-core-servicerequest", "qicore-device": None, "qicore-devicerequest": None,
      "qicore-condition-problems-health-concerns": "us-core-condition-problems-health-concerns", "qicore-condition-encounter-diagnosis": "us-core-condition-encounter-diagnosis",
      "qicore-observation-lab": "us-core-observation-lab", "qicore-observation-screening-assessment": "us-core-observation-screening-assessment", "qicore-simple-observation": "us-core-simple-observation"}
def convert(profiles):
    out = []
    for p in profiles:
        if p.startswith(QI):
            name = p[len(QI):]
            if level == "qicore": out.append(p + "|6.0.0")
            elif level == "uscore":
                u = US.get(name)
                if u: out.append(USC + u + "|6.1.0")
        elif p.startswith(USC):
            out.append(p + ("|6.1.0" if level in ("uscore", "qicore") else ""))
    return out
n = 0
for f in glob.glob(os.path.join(src, "*.json")):
    b = json.load(open(f))
    for e in b.get("entry", []):
        r = e.get("resource", {}); m = r.get("meta", {})
        if "profile" in m:
            if level == "r4": m.pop("profile")
            else:
                new = convert(m["profile"])
                if new: m["profile"] = new
                else: m.pop("profile")
            if not m: r.pop("meta", None)
    json.dump(b, open(os.path.join(dst, os.path.basename(f)), "w")); n += 1
print(f"level {level}: {n} bundles written to {dst}")
