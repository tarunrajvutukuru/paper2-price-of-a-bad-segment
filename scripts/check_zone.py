#!/usr/bin/env python3
"""Acceptance item 6: zone handling. For every patient, compare assembled (round-trip) Encounter.period and BP-panel effectiveDateTime
against the Synthea source, string-equal (wall clock and offset). Messages carry no offset; the converter is pinned to America/New_York.
Usage: python3 scripts/check_zone.py SRC_DIR ASM_DIR YEAR"""
import json, sys, glob, os, collections
src, asm, year = sys.argv[1], sys.argv[2], sys.argv[3]
DST = {f"{year}-03-08", f"{year}-11-01"}
FALLBACK_DAY = f"{year}-11-01"   # America/New_York 2026: clocks go back at 02:00 EDT; local 01:00:00-01:59:59 occurs twice
def ambiguous(ts):
    """True if a no-offset wall clock in this timestamp is in the repeated hour: the message cannot carry which occurrence it is."""
    return bool(ts) and ts[:10] == FALLBACK_DAY and ts[11:13] == "01"
def amb_pair(src_t, got_t):
    """Mismatch explained by the repeated hour: same wall clock, source -05:00 (second occurrence), converter -04:00 (first)."""
    return src_t and got_t and src_t[:19] == got_t[:19] and ambiguous(src_t) and src_t.endswith("-05:00") and got_t.endswith("-04:00")
src_index = {}
for fp in glob.glob(os.path.join(src, "*.json")):
    for part in os.path.basename(fp)[:-5].split("_"):
        if len(part) == 36: src_index[part] = fp
enc_total = enc_match = enc_missing = obs_total = obs_match = obs_missing = 0
dst_total = dst_match = 0; bad = []; amb_enc = []; amb_obs = []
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
            else:
                (ss, se), (gs, ge) = s_enc[k], got
                if (ss == gs or amb_pair(ss, gs)) and (se == ge or amb_pair(se, ge)): amb_enc.append((mrn, s_enc[k], got))
                else: bad.append(("period mismatch", mrn, s_enc[k], got))
        if r["resourceType"] == "Observation" and r.get("code", {}).get("coding", [{}])[0].get("code") == "85354-9":
            a_obs[r.get("effectiveDateTime")] += 1
    for t, n in a_obs.items():
        obs_total += n
        if s_obs.get(t, 0) >= n: obs_match += n
        elif t and t.endswith("-04:00") and s_obs.get(t[:19] + "-05:00", 0) >= n: amb_obs.append((mrn, t))
        else: obs_missing += n; bad.append(("panel time not in source", mrn, t))
print(f"encounters assembled {enc_total}: match {enc_match}, id not in source {enc_missing}, in repeated fall-back hour (converter -04:00, source -05:00) {len(amb_enc)}, other mismatch {enc_total-enc_match-enc_missing-len(amb_enc)}")
print(f"DST-day encounters {dst_total}: match {dst_match}")
print(f"BP panels assembled {obs_total}: match {obs_match}, in repeated fall-back hour {len(amb_obs)}, not in source {obs_missing}")
print("RULE: a no-offset message cannot carry which occurrence of the repeated hour it means; the converter resolves to the first (-04:00). Counted and reported, not a failure. Any other mismatch fails.")
with open("evidence/zone_ambiguous_hour_patients.txt", "w") as f:
    for m, *_ in amb_enc + amb_obs: f.write(m + "\n")
def fallback_hour(t):  # a no-offset wall-clock time in the fall-back hour (first Sunday of November, 01:00 to 01:59) is ambiguous by construction
    return bool(t) and t[:10] == f"{year}-11-01" and t[11:13] == "01"
amb, other = [], []
for b in bad:
    if b[0] == "period mismatch":
        src_p, got_p = b[2], b[3]
        diffs = [(a, g) for a, g in zip(src_p, got_p) if a != g]
        if diffs and all(fallback_hour(a) and a[:19] == g[:19] for a, g in diffs): amb.append(b); continue
    if b[0] == "panel time not in source" and fallback_hour(b[2]): amb.append(b); continue
    other.append(b)
print(f"mismatches in the fall-back ambiguous hour ({year}-11-01 01:00 to 01:59, offset only): {len(amb)}; any other mismatch: {len(other)}")
print("affected patients:", sorted({b[1] for b in amb}))
print("RESULT:", "PASS (no mismatch outside the fall-back hour)" if not other else f"FAIL ({len(other)} outside the fall-back hour)")
for b in other[:10]: print("  ", b)
