#!/usr/bin/env python3
"""Acceptance item 6: zone handling. For every patient, compare assembled (round-trip) Encounter.period and BP-panel effectiveDateTime
against the Synthea source, string-equal (wall clock and offset). Messages carry no offset; the converter is pinned to America/New_York.
Usage: python3 scripts/check_zone.py SRC_DIR ASM_DIR YEAR"""
import json, sys, glob, os, collections
src, asm, year = sys.argv[1], sys.argv[2], sys.argv[3]
DST = {f"{year}-03-08", f"{year}-11-01"}
src_index = {}
for fp in glob.glob(os.path.join(src, "*.json")):
    for part in os.path.basename(fp)[:-5].split("_"):
        if len(part) == 36: src_index[part] = fp
enc_total = enc_match = enc_missing = obs_total = obs_match = obs_missing = 0
dst_total = dst_match = 0; bad = []
for fp in glob.glob(os.path.join(asm, "*.json")):
    mrn = os.path.basename(fp)[:-5]
    sfp = src_index.get(mrn)
    if not sfp: bad.append(("no source", mrn)); continue
    s_enc, s_obs = {}, collections.Counter()
    for e in json.load(open(sfp)).get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "Encounter" and r.get("period", {}).get("start", "")[:4] == year:
            s_enc[r["id"]] = (r["period"].get("start"), r["period"].get("end"))
        if r["resourceType"] == "Observation" and r.get("code", {}).get("coding", [{}])[0].get("code") == "85354-9" and r.get("effectiveDateTime", "")[:4] == year:
            s_obs[r["effectiveDateTime"]] += 1
    a_obs = collections.Counter()
    for e in json.load(open(fp)).get("entry", []):
        r = e["resource"]
        if r["resourceType"] == "Encounter":
            ids = [i.get("value") for i in r.get("identifier", [])]
            k = next((i for i in ids if i in s_enc), None)
            enc_total += 1
            if k is None: enc_missing += 1; bad.append(("encounter id not in source", mrn, ids[:1])); continue
            got = (r.get("period", {}).get("start"), r.get("period", {}).get("end"))
            isdst = (s_enc[k][0] or "")[:10] in DST
            dst_total += isdst
            if got == s_enc[k]: enc_match += 1; dst_match += isdst
            else: bad.append(("period mismatch", mrn, s_enc[k], got))
        if r["resourceType"] == "Observation" and r.get("code", {}).get("coding", [{}])[0].get("code") == "85354-9":
            a_obs[r.get("effectiveDateTime")] += 1
    for t, n in a_obs.items():
        obs_total += n
        if s_obs.get(t, 0) >= n: obs_match += n
        else: obs_missing += n; bad.append(("panel time not in source", mrn, t))
print(f"encounters assembled {enc_total}: match {enc_match}, id not in source {enc_missing}, mismatched {enc_total-enc_match-enc_missing}")
print(f"DST-day encounters {dst_total}: match {dst_match}")
print(f"BP panels assembled {obs_total}: match {obs_match}, not in source {obs_missing}")
print("RESULT:", "PASS" if not bad else f"FAIL ({len(bad)})")
for b in bad[:10]: print("  ", b)
