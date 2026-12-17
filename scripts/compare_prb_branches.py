#!/usr/bin/env python3
"""Compare the Conditions each converter made of the PRB branch probes. Usage: compare_prb_branches.py C1_OUT C2_OUT EXPECTED_JSON [ZONE]
Per probe, per Condition (keyed by the urn:id:extID identifier from PRB-4), per field: the expectation from the first converter's
Condition.yml, the first converter's value, the second's. Gate criterion: second == first on every field. Dates are compared as
instants; a date without an offset is read in ZONE (the zone both converters ran under). c1 == expectation is reported, not gated."""
import json, sys, os, glob, re
from datetime import datetime
from zoneinfo import ZoneInfo
c1d, c2d, expf = sys.argv[1:4]; Z = ZoneInfo(sys.argv[4] if len(sys.argv) > 4 else "America/New_York")
exp = json.load(open(expf)); DATES = {"onset", "abat", "rec", "asserted"}
def conds(o):
    if isinstance(o, dict):
        if o.get("resourceType") == "Condition": yield o
        for v in o.values(): yield from conds(v)
    elif isinstance(o, list):
        for v in o: yield from conds(v)
def load(d):
    out = {}
    for fp in glob.glob(os.path.join(d, "**", "*.json"), recursive=True):
        m = re.search(r"(B\d\d)", os.path.relpath(fp, d))
        if not m: continue
        o = json.load(open(fp))
        if isinstance(o, dict) and isinstance(o.get("FhirResource"), (dict, str)):
            o = o["FhirResource"]; o = json.loads(o) if isinstance(o, str) else o
        for c in conds(o):
            ext = next((i.get("value") for i in c.get("identifier", []) if i.get("system") == "urn:id:extID"), None)
            out[(m.group(1), ext)] = c
    return out
def code(cc): return ((cc or {}).get("coding") or [{}])[0].get("code") or "-"
def fields(c):
    if c is None: return None
    ext = next((e.get("valueDateTime") for e in c.get("extension", []) if e.get("url", "").endswith("condition-assertedDate")), None)
    vn = next((i.get("value") for i in c.get("identifier", []) if code(i.get("type")) == "VN"), None)
    onset = c.get("onsetDateTime") or ("str:" + c["onsetString"] if c.get("onsetString") else None)
    return dict(cs=code(c.get("clinicalStatus")), vs=code(c.get("verificationStatus")), cat=code((c.get("category") or [None])[0]),
                code=code(c.get("code")), onset=onset or "-", abat=c.get("abatementDateTime") or "-", rec=c.get("recordedDate") or "-",
                asserted=ext or "-", sev=code(c.get("severity")), vn=vn or "-", enc="y" if c.get("encounter") else "n")
def inst(v):
    if v in ("-", None) or str(v).startswith("str:"): return v
    try:
        d = datetime.fromisoformat(v.replace("Z", "+00:00"))
        return (d if d.tzinfo else d.replace(tzinfo=Z)).timestamp()
    except ValueError: return v
def shape(f, v): return v if f not in DATES or v in ("-",) or str(v).startswith("str:") else "set"
C1, C2 = load(c1d), load(c2d); rows = []; bad = 0; pred_miss = 0
for p in sorted(exp):
    for ext, e in exp[p]["conditions"].items():
        a, b = fields(C1.get((p, ext))), fields(C2.get((p, ext)))
        if a is None or b is None:
            bad += 1; print(f"{p} {ext}: MISSING in {'c1' if a is None else ''} {'c2' if b is None else ''}"); continue
        for f in e:
            eq = (inst(a[f]) == inst(b[f])) if f in DATES else a[f] == b[f]
            pe = shape(f, a[f]) == e[f]
            bad += not eq; pred_miss += not pe
            if not eq or not pe or f in ("cs", "vs", "cat", "onset"):
                print(f"{p} {ext:9} {f:8} exp={e[f]:18} c1={str(a[f])[:26]:26} c2={str(b[f])[:26]:26} {'' if eq else 'C2!=C1'} {'' if pe else 'C1!=EXP'}")
n = sum(len(v["conditions"]) for v in exp.values())
print(f"conditions {n}; fields compared {n * len(next(iter(next(iter(exp.values()))['conditions'].values())))}; c2!=c1 {bad}; c1!=expectation {pred_miss}")
sys.exit(1 if bad else 0)
