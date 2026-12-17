#!/usr/bin/env python3
"""Clean-arm difference inventory, first converter (REF) against c2+ (TEST), on the assembled per-patient bundles.
Definition, fixed before the full run (2026-12-17): a difference is SUBSTANTIVE if it changes a measure-read projection of a resource;
every other difference is NON-SUBSTANTIVE and is listed by JSON path. Projections (dates compared as instants; a date without an offset
is read in America/New_York; references compared by presence only, since ids differ by design):
  Patient: gender, birthDate
  Encounter: status, class code, type codings, period start and end
  Condition: category codings, code codings, clinicalStatus, verificationStatus, onset, abatement, encounter present
  Observation: status, category codings, code codings, effective, valueQuantity (value, unit code), valueCodeableConcept codings,
               components (code codings, value), encounter present
  every other type in either measure's data requirements (coverage matrix): status, intent, code or medication codings, top-level dates
  Revisions during the 400-patient test, before the full run: numbers compared as numbers (120 and 120.0 had compared unequal as
  text); intent added after the test showed ServiceRequest intent differing. Each differing element is reported with the codes of
  the resources involved, so a difference on a resource no value set selects is visible as such.
  Organization, Location, Specimen, Practitioner: not read by either measure; counted, not projected.
Per patient and type the projections are compared as multisets, so entry order cannot count as substantive; order differences are
counted separately. Usage: c2_nonsubstantive_diff.py REF_DIR TEST_DIR OUT_MD [--limit N] [--workers W]"""
import json, os, sys, argparse, collections
from datetime import datetime
from zoneinfo import ZoneInfo
from multiprocessing import Pool
Z = ZoneInfo("America/New_York"); UNREAD = {"Organization", "Location", "Specimen", "Practitioner", "PractitionerRole"}
def inst(v):
    if not isinstance(v, str) or len(v) < 11: return v
    try:
        d = datetime.fromisoformat(v.replace("Z", "+00:00")); return (d if d.tzinfo else d.replace(tzinfo=Z)).timestamp()
    except ValueError: return v
def cc(x):
    if not x: return frozenset()
    if isinstance(x, list): return frozenset().union(*[cc(i) for i in x])
    return frozenset((c.get("system"), c.get("code")) for c in x.get("coding", []))
def code1(x): return ((x or {}).get("coding") or [{}])[0].get("code")
def per(x): return (inst((x or {}).get("start")), inst((x or {}).get("end")))
def val(r):
    q = r.get("valueQuantity")
    return ((float(q["value"]) if isinstance(q.get("value"), (int, float)) else q.get("value"), q.get("code") or q.get("unit")) if q else None, cc(r.get("valueCodeableConcept")), r.get("valueString"))
NAMES = {"Patient": ("gender", "birthDate"), "Encounter": ("status", "class", "type", "period"),
         "Condition": ("category", "code", "clinicalStatus", "verificationStatus", "onset", "abatement", "encounter"),
         "Observation": ("status", "category", "code", "effective", "effectivePeriod", "value", "components", "encounter")}
OTHER = ("status", "code", "medication", "dates", "periods", "intent")
def proj(r):
    t = r["resourceType"]
    if t == "Patient": return (r.get("gender"), r.get("birthDate"))
    if t == "Encounter": return (r.get("status"), (r.get("class") or {}).get("code"), cc(r.get("type")), per(r.get("period")))
    if t == "Condition": return (cc(r.get("category")), cc(r.get("code")), code1(r.get("clinicalStatus")), code1(r.get("verificationStatus")),
                                 inst(r.get("onsetDateTime")), inst(r.get("abatementDateTime")), bool(r.get("encounter")))
    if t == "Observation":
        comps = tuple(sorted((tuple(sorted(cc(c.get("code")), key=str)), str(val(c))) for c in r.get("component", [])))
        return (r.get("status"), cc(r.get("category")), cc(r.get("code")), inst(r.get("effectiveDateTime")), per(r.get("effectivePeriod")),
                str(val(r)), comps, bool(r.get("encounter")))
    dates = tuple(sorted((k, str(inst(v))) for k, v in r.items() if isinstance(v, str) and (k.endswith("DateTime") or k in ("authoredOn", "issued"))))
    pers = tuple(sorted((k, per(v)) for k, v in r.items() if k.endswith("Period") and isinstance(v, dict)))
    return (r.get("status"), cc(r.get("code")), cc(r.get("medicationCodeableConcept")), dates, pers, r.get("intent"))
def paths(o, pre, out):
    if isinstance(o, dict):
        for k, v in o.items(): paths(v, pre + "." + k, out)
    elif isinstance(o, list):
        for v in o: paths(v, pre, out)
    else: out.add(pre)
def one(args):
    ref, test, f = args
    A = [e["resource"] for e in json.load(open(os.path.join(ref, f)))["entry"]]
    B = [e["resource"] for e in json.load(open(os.path.join(test, f)))["entry"]]
    res = {"types": collections.Counter(), "path": {"ref": collections.Counter(), "test": collections.Counter()}, "subst": collections.Counter(),
           "subst_res": collections.Counter(), "ex": [], "order": 0, "count_diff": collections.Counter(), "elem": collections.Counter()}
    ta, tb = collections.Counter(r["resourceType"] for r in A), collections.Counter(r["resourceType"] for r in B)
    for t in ta | tb:
        res["types"][(t, "ref")] += ta[t]; res["types"][(t, "test")] += tb[t]
        if ta[t] != tb[t]: res["count_diff"][t] += 1
    for arm, R in (("ref", A), ("test", B)):
        for r in R:
            s = set(); paths(r, r["resourceType"], s); res["path"][arm].update(s)
    if [r["resourceType"] for r in A if r["resourceType"] not in UNREAD] != [r["resourceType"] for r in B if r["resourceType"] not in UNREAD]: res["order"] = 1
    for t in (set(ta) | set(tb)) - UNREAD:
        pa = collections.Counter(proj(r) for r in A if r["resourceType"] == t); pb = collections.Counter(proj(r) for r in B if r["resourceType"] == t)
        if pa != pb:
            res["subst"][t] += 1; res["subst_res"][t] += sum(((pa - pb) + (pb - pa)).values())
            names = NAMES.get(t, OTHER)
            for i, nm in enumerate(names):
                ci = {"Condition": 1, "Observation": 2}.get(t, 1)  # index of the code codings in this type's projection
                key = lambda p: (p[ci] if t not in ("Patient", "Encounter") else None, p[i])
                ea = collections.Counter(key(p) for p in pa.elements()); eb = collections.Counter(key(p) for p in pb.elements())
                d = (ea - eb) + (eb - ea)
                for (codes, _), n in d.items():
                    res["elem"][(t, nm, ",".join(sorted(str(c[1]) for c in (codes if isinstance(codes, frozenset) else ()) if c[1]))[:60])] += n
            if len(res["ex"]) < 2: res["ex"].append((f, t, str(list((pa - pb).elements())[:1])[:300], str(list((pb - pa).elements())[:1])[:300]))
    return res
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ref"); ap.add_argument("test"); ap.add_argument("out")
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--workers", type=int, default=6); a = ap.parse_args()
    files = sorted(f for f in os.listdir(a.ref) if f.endswith(".json") and os.path.exists(os.path.join(a.test, f)))
    missing = len([f for f in os.listdir(a.ref) if f.endswith(".json")]) - len(files)
    if a.limit: files = files[:a.limit]
    T = {"types": collections.Counter(), "path": {"ref": collections.Counter(), "test": collections.Counter()}, "subst": collections.Counter(),
         "subst_res": collections.Counter(), "ex": [], "order": 0, "count_diff": collections.Counter(), "elem": collections.Counter()}
    with Pool(a.workers) as p:
        for r in p.imap_unordered(one, [(a.ref, a.test, f) for f in files], chunksize=50):
            for k in ("types", "subst", "subst_res", "count_diff", "elem"): T[k].update(r[k])
            T["path"]["ref"].update(r["path"]["ref"]); T["path"]["test"].update(r["path"]["test"]); T["order"] += r["order"]
            if len(T["ex"]) < 6: T["ex"] += r["ex"]
    L = [f"# Clean-arm difference inventory: {a.ref} (ref) against {a.test} (test)", "",
         f"Patients compared {len(files)}; in ref but not test {missing}. Python {sys.version.split()[0]}. Definition: see scripts/c2_nonsubstantive_diff.py docstring.", "",
         "## Substantive (measure-read projections)", "", "| type | patients differing | resources differing |", "|---|---|---|"]
    types = sorted({t for t, _ in T["types"]})
    for t in types:
        if t not in UNREAD: L.append(f"| {t} | {T['subst'][t]} | {T['subst_res'][t]} |")
    L += ["", "Projection elements that differ (resources counted on both sides, with the codes of the resources involved):", "", "| type | element | codes | resources |", "|---|---|---|---|"]
    for (t, nm, codes), n in sorted(T["elem"].items()): L.append(f"| {t} | {nm} | {codes} | {n} |")
    L.append(f"\nsubstantive total: {sum(T['subst'].values())} patient-type pairs")
    for e in T["ex"]: L.append(f"- example {e[0]} {e[1]}: ref-only {e[2]} / test-only {e[3]}")
    L += ["", "## Non-substantive: resource counts", "", "| type | ref | test | patients with a different count | read by a measure |", "|---|---|---|---|---|"]
    for t in types: L.append(f"| {t} | {T['types'][(t, 'ref')]} | {T['types'][(t, 'test')]} | {T['count_diff'][t]} | {'no' if t in UNREAD else 'yes'} |")
    L += ["", f"Patients whose order of measure-read entries differs: {T['order']} (compared as multisets above, so order cannot change a projection)", "",
          "## Non-substantive: JSON paths present in one arm only, or in a different number of resources", "", "| path | ref resources | test resources |", "|---|---|---|"]
    allp = set(T["path"]["ref"]) | set(T["path"]["test"])
    for pth in sorted(allp):
        r, s = T["path"]["ref"][pth], T["path"]["test"][pth]
        if r != s: L.append(f"| {pth} | {r} | {s} |")
    open(a.out, "w").write("\n".join(L) + "\n")
    print(f"patients {len(files)}; substantive patient-type pairs {sum(T['subst'].values())}; order differs {T['order']}; paths differing {sum(1 for p in allp if T['path']['ref'][p] != T['path']['test'][p])}")

if __name__ == "__main__":
    main()
