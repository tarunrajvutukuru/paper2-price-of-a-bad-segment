#!/usr/bin/env python3
"""Pre-freeze audit (step 12a; the tag waits for it). Checks, each reported PASS, REVIEW (a list for the author to read) or FAIL:
A names: stale labels in the protocol and registration texts; B no AI-tool names in tracked files or in any commit; C private names (employer and
other proprietary terms) read from a file OUTSIDE the repository (~/.paper2_private_terms, one term per line, written by the author; never
committed, never printed: counts only); D every path cited in protocol/, docs/ and README.md exists (regenerable pkgs/ data listed apart);
E pins recomputed (author template, shipped templates, validator jar, Synthea jar, benchmark file, converter commit, runtimes);
F runner dry runs (core grid 57 streams, H5 18 streams); G git hygiene (clean, pushed, no large blobs, pkgs ignored); H references
(every verified.md row stamped); I nothing post-tag exists; registry counts and c2-shipped placement; evidence listed both ways and the registration text's paths; single author. The clean-clone dry run (scripts/dry_run_fresh_clone.sh) is run separately.
Usage: python3 scripts/prefreeze_audit.py   (writes evidence/prefreeze_audit_<date>.md; exit 1 if any FAIL)"""
import os, re, subprocess, hashlib, glob, datetime, sys
R = []; sh = lambda c: subprocess.run(c, shell=True, capture_output=True, text=True)
def rec(check, status, detail): R.append((check, status, detail))
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
TEXTS = sorted(glob.glob("protocol/*.md") + glob.glob("docs/*.md") + ["README.md", "protocol/references/verified.md"])
# A names
stale = {"independent pre-check": r"independent pre-check", "two thirds (outside correction notes)": r"two thirds",
         "label c2) / suffix -c2) (old H5 naming)": r"label c2\)|suffix -c2\)", "CMS2FHIR as a pinned measure": r"CMS2FHIR-v1\.0\.000, CMS165",
         "cm4 named as the clean arm": r"cm4 the clean arm for the grid"}
for name, pat in stale.items():
    hits = [f"{f}:{i+1}" for f in TEXTS if os.path.exists(f) for i, l in enumerate(open(f, errors="ignore")) if re.search(pat, l)
            and not re.search(r"corrected|correction|supersed|replac|was wrong|amended", l)]
    rec(f"A names: {name}", "PASS" if not hits else "REVIEW", ", ".join(hits[:8]) or "none")
bare = [f"{f}:{i+1}" for f in ["protocol/PROTOCOL.md", "protocol/direction-table.md", "protocol/methods-conventions.md", "protocol/registry-block-a.md"]
        for i, l in enumerate(open(f, errors="ignore")) if re.search(r"(?<![\w-])c2(?![+_\w-])", l)]
rec("A names: bare 'c2' (read each: fine where it means the converter, not the arm)", "REVIEW" if bare else "PASS", f"{len(bare)} lines: " + ", ".join(bare[:15]))
# B AI-tool names
AI = r"\b(claude|anthropic|chatgpt|openai|gpt-[0-9]|copilot|gemini|large language model|llm)\b"
head = sh(f"git grep -I -i -n -E '{AI}' -- . ':!pkgs'").stdout.strip().splitlines()
hist = sh(f"git rev-list --all | xargs -n 50 git grep -I -i -l -E '{AI}' 2>/dev/null | cut -d: -f2- | sort -u").stdout.strip().splitlines()
msgs = sh(f"git log --all --format=%h%x09%s%x09%b | grep -i -E '{AI}'").stdout.strip().splitlines()
rec("B AI-tool names, tracked files at HEAD", "PASS" if not head else "FAIL", "; ".join(head[:10]) or "none")
rec("B AI-tool names, any file in any commit", "PASS" if not hist else "REVIEW", "; ".join(hist[:10]) or "none")
rec("B AI-tool names, commit messages", "PASS" if not msgs else "REVIEW", "; ".join(m[:80] for m in msgs[:5]) or "none")
# C private names (counts only)
pf = os.path.expanduser("~/.paper2_private_terms")
if not os.path.exists(pf): rec("C private names", "FAIL", "~/.paper2_private_terms not found: the author writes it (one term per line) and reruns")
else:
    terms = [t.strip() for t in open(pf) if t.strip() and not t.startswith("#")]
    for k, t in enumerate(terms, 1):
        q = t.replace("'", "'\\''")
        n_head = len(sh(f"git grep -I -i -F -l -e '{q}' -- . ':!pkgs'").stdout.split())
        n_hist = len(set(sh(f"git rev-list --all | xargs -n 50 git grep -I -i -F -l -e '{q}' 2>/dev/null | cut -d: -f2-").stdout.split()))
        n_msg = len(sh(f"git log --all --format=%s%n%b | grep -i -F -e '{q}'").stdout.splitlines())
        rec(f"C private term #{k} (not printed)", "PASS" if n_head + n_hist + n_msg == 0 else "FAIL", f"files at HEAD {n_head}; files in history {n_hist}; commit-message lines {n_msg}")
# D cited paths
pat = re.compile(r"\b((?:evidence|protocol|scripts|docs|tests|tools|results|pkgs)/[A-Za-z0-9_.+/-]+)")
miss, data = set(), set()
for f in TEXTS:
    for p in pat.findall(open(f, errors="ignore").read()):
        p = p.rstrip(".,;:)/-")
        if any(c in p for c in "*<>") or p.endswith("_") or not p: continue
        if not os.path.exists(p): (data if p.startswith(("pkgs/", "results/raw")) else miss).add(f"{p} (in {f})")
rec("D cited paths exist (outside regenerable data)", "PASS" if not miss else "FAIL", "; ".join(sorted(miss)[:25]) or "all present")
rec("D cited regenerable data paths absent (pkgs/, results/raw)", "REVIEW" if data else "PASS", "; ".join(sorted(data)[:25]) or "none")
# E pins
def pin(name, ok, got): rec(f"E pin: {name}", "PASS" if ok else "FAIL", got)
t = sha("tools/c2_templates/PPR_PC1.liquid"); pin("author template v3", t.startswith("e6e96e6946e754e2"), t[:16])
fl = sorted(glob.glob("tools/fhir-converter/data/Templates/Hl7v2/**/*", recursive=True)); fl = [x for x in fl if os.path.isfile(x)]
rel = sorted("./" + os.path.relpath(x, "tools/fhir-converter/data/Templates/Hl7v2") for x in fl)  # the 2026-12-15 method: find . -type f | sort | per-file sha256, hashed
lines = "".join(f"{sha(os.path.join('tools/fhir-converter/data/Templates/Hl7v2', r[2:]))}  {r}\n" for r in rel)
d = hashlib.sha256(lines.encode()).hexdigest(); pin(f"shipped template directory ({len(fl)} files)", len(fl) == 916, f"{len(fl)} files; dir hash {d[:16]} (pinned prefix b1abbd0fb1651482; method: find . -type f | sort, sha256 per file, the list hashed)")
if not d.startswith("b1abbd0fb1651482"): R[-1] = (R[-1][0], "REVIEW" if len(fl) == 916 else "FAIL", R[-1][2])
v = sha("tools/validator/validator_cli.jar"); pin("validator jar 7.0.10", v.startswith("ffbde7e60e6a949a"), v[:16])
s = sha("pkgs/synthea/synthea-with-dependencies.jar"); pin("Synthea jar", s == "ce69a14c66477ff8e571cf3455f10beb214f189a48dd99ee9a16d899fb259724", s[:16])
b = glob.glob("pkgs/benchmarks/*2026*Benchmarks*.csv"); bs = sha(b[0]) if b else "missing"; pin("2026 benchmark CSV", bs.startswith("c2bcbe0aff6d49f1"), bs[:16])
c = sh("git -C tools/fhir-converter rev-parse --short=7 HEAD").stdout.strip(); pin("second converter commit", c == "5af2dcf", c)
dn = sh("export DOTNET_ROOT=$HOME/.dotnet; $HOME/.dotnet/dotnet --version").stdout.strip(); pin(".NET SDK 8.0.428", dn == "8.0.428", dn)
rt = sh("$HOME/.dotnet/dotnet --list-runtimes | grep NETCore.App").stdout.strip(); pin(".NET runtime 8.0.34", "8.0.34" in rt, rt[:60])
fq = sh("fqm-execution --version 2>/dev/null || npm ls -g fqm-execution 2>/dev/null | grep fqm").stdout.strip(); pin("fqm-execution 1.8.6", "1.8.6" in fq, fq[:60])
pv = sh("grep -A1 '<artifactId>hl7v2-fhir-converter</artifactId>' tools/v2fhir/pom.xml | grep -o '<version>[^<]*'").stdout.strip()
rec("E pin: first converter dependency hl7v2-fhir-converter 1.0.19 (pom)", "PASS" if pv == "<version>1.0.19" else "FAIL", pv[:60])
pt = [l for l in open("protocol/PROTOCOL.md") if l.startswith("| Measure packages")]
rec("E pins table: measure packages row names CMS122", "PASS" if pt and "CMS122" in pt[0] else "FAIL", pt[0].strip()[:140] if pt else "row missing")
# F runners
g = sh("DRY=1 bash scripts/run_core_grid.sh | grep -o 'dry run: [0-9]* streams'").stdout.strip(); rec("F core grid dry run", "PASS" if g == "dry run: 57 streams" else "FAIL", g or "no output")
h = sh("DRY=1 bash scripts/run_h5_grid.sh | grep -o 'dry run: [0-9]* streams'").stdout.strip(); rec("F H5 dry run", "PASS" if h == "dry run: 18 streams" else "FAIL", h or "no output")
ho = sh("DRY=1 MSGSRC=hold CLEAN=hold bash scripts/run_core_grid.sh \"11 12\" \"holdout\" | grep -o 'dry run: [0-9]* streams'").stdout.strip()
rec("F holdout dry run (seeds 11, 12; sources not generated, as sealed)", "PASS" if ho == "dry run: 36 streams" else "FAIL", ho or "no output")
# G git
st = "\n".join(l for l in sh("git status --porcelain").stdout.strip().splitlines() if not re.search(r"evidence/(prefreeze_audit_[0-9-]+\.md|INDEX\.md)$", l))
rec("G working tree clean (the audit's own two outputs excepted)", "PASS" if not st else "FAIL", st[:200] or "clean")
sh("git fetch -q origin"); ah = sh("git rev-list --left-right --count origin/main...HEAD").stdout.split()
rec("G local equals GitHub", "PASS" if ah == ["0", "0"] else "REVIEW", f"behind {ah[0] if ah else '?'}, ahead {ah[1] if len(ah) > 1 else '?'} (push before tagging)")
big = sh("git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' | awk '$1==\"blob\" && $2>20000000 {print $2, $3}'").stdout.strip()
rec("G no blob over 20 MB in history", "PASS" if not big else "REVIEW", big[:200] or "none")
rec("G pkgs/ ignored", "PASS" if sh("git check-ignore -q pkgs/x && echo y").stdout.strip() == "y" else "FAIL", "pkgs/ in .gitignore")
# H references
rows = [l for l in open("protocol/references/verified.md") if l.startswith("| 20")]
un = [l[:60] for l in rows if not re.search(r"opened by|\| author", l)]
rec(f"H verified.md: {len(rows)} rows, each stamped", "PASS" if not un else "FAIL", "; ".join(un) or "all stamped")

# A2 registry and texts agree
import csv as _csv
rows = list(_csv.DictReader(open("protocol/registry-block-a.csv")))
tiers = {}
for r in rows: tiers[r["tier"]] = tiers.get(r["tier"], 0) + 1
ok = len(rows) == 222 and tiers.get("core") == 108 and tiers.get("holdout") == 72 and tiers.get("secondary-c2+") == 30 and tiers.get("structural-c2+") == 6 and all(r["class"] == "MRG" for r in rows if r["tier"] == "structural-c2+")
rec("A registry: 222 rows; 108 core; 72 holdout; 30 secondary-c2+; 6 structural-c2+ (all MRG)", "PASS" if ok else "FAIL", f"rows {len(rows)}; tiers {tiers}")
dt = open("protocol/direction-table.md").read(); in_csv = "c2-shipped" in open("protocol/registry-block-a.csv").read()
rec("A c2-shipped in the structural-rows table and in no grid row", "PASS" if ("| c2-shipped" in dt and not in_csv) else "FAIL", f"direction table {'yes' if '| c2-shipped' in dt else 'NO'}; registry {'YES' if in_csv else 'no'}")
# I nothing post-tag exists
core_labels = {r["stream_label"] for r in rows}
names = []
for base in ("results", "results/raw", "evidence", "pkgs/v2inj", "pkgs/v2asm", "pkgs/v2conv", "pkgs/v2conv_c2/inj"):
    if os.path.isdir(base): names += [os.path.join(base, x) for x in os.listdir(base)]
lab_re = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(sorted(map(re.escape, core_labels), key=len, reverse=True)) + r")(?![0-9])")
hold_re = re.compile(r"(?<![A-Za-z])(NV|CS|TZa|TZb|DOB|MRG|SPL|NEG|CO)\d+s1[12](?![0-9])|20261220")
post = [n for n in names if lab_re.search(os.path.basename(n)) or hold_re.search(os.path.basename(n))]
rec("I no output of a core, H5 or holdout stream; nothing of the holdout population (20261220)", "PASS" if not post else "FAIL", "; ".join(post[:15]) or "none")
# D2 evidence listed both ways, and the registration text's paths
P = open("protocol/PROTOCOL.md").read(); a = P.index("## Observed before the tag"); b = P.index("\n## ", a + 5); sec = P[a:b]
listed = {x.rstrip(".,;:)") for x in re.findall(r"evidence/[A-Za-z0-9_.+/-]+", sec)}
missing_l = [x for x in sorted(listed) if not os.path.exists(x)]
rec("D 'Observed before the tag': every listed evidence file exists", "PASS" if not missing_l else "FAIL", "; ".join(missing_l) or f"{len(listed)} listed, all present")
ev = sorted(os.path.join("evidence", x) for x in os.listdir("evidence") if os.path.isfile(os.path.join("evidence", x)) and x != "INDEX.md")
def title(f):
    try:
        for l in open(f, errors="ignore"):
            l = l.strip().lstrip("#").strip()
            if l: return l[:150].replace("|", "/")
    except Exception: pass
    return "(binary)"
IX = ["# Evidence index (generated by scripts/prefreeze_audit.py; do not edit by hand)", "", "| file | first line |", "|---|---|"]
IX += [f"| {os.path.basename(f)} | {title(f)} |" for f in ev]
open("evidence/INDEX.md", "w").write("\n".join(IX) + "\n")
rec("D evidence/INDEX.md generated, every evidence file listed", "PASS", f"{len(ev)} files")
runlike = re.compile(r"(gate|structural|clean_arm|pilot|dry_run|_run1|grid|splice|subset_equals)")
unl = [os.path.basename(x) for x in ev if x not in listed and runlike.search(os.path.basename(x)) and not x.endswith(".log")]
rec("D run-like evidence files not named in 'Observed before the tag' (each: named in its own section, or add it)", "REVIEW" if unl else "PASS", ", ".join(unl) or "none")
osf = ["evidence/cm5_clean_arm_2026-12-15.md", "evidence/structural_arms_2026-12-13.md", "evidence/structural_arms_c2_2026-12-17.md",
       "evidence/c2_clean_gates_2026-12-16.md", "evidence/c2_zone_probe_2026-12-17.txt", "evidence/checklist_item2_injection_2026-12-13.md",
       "evidence/checklist_item9_delta_controls_2026-12-14.md", "evidence/splice_gates_2026-12-14.md", "evidence/subset_equals_full_2026-12-14.md",
       "evidence/dry_run_fresh_clone_2026-12-15.txt", "evidence/c2_inventory_clean_2026-12-17.md", "protocol/PROTOCOL.md", "protocol/direction-table.md",
       "protocol/registry-block-a.md", "protocol/methods-conventions.md", "protocol/methods-conventions-prose.md", "protocol/injector-spec.md",
       "protocol/seeds.md", "protocol/run-plan.md", "scripts/bootstrap_components.py"]
mo = [x for x in osf if sh(f"git ls-files --error-unmatch '{x}'").returncode != 0]
rec(f"D registration text: {len(osf)} cited paths tracked at HEAD", "PASS" if not mo else "FAIL", "; ".join(mo) or "all tracked")
# G2 single author
au = sorted(set(sh("git log --all --use-mailmap --format='%aN <%aE>'").stdout.strip().splitlines()))
co = sorted(set(sh("git log --all --use-mailmap --format='%cN <%cE>'").stdout.strip().splitlines()))
rec("G single author and committer in history (.mailmap applied)", "PASS" if len(au) == 1 and len(co) <= 1 else "REVIEW", f"authors {len(au)}; committers {len(co)}")
# write
today = datetime.date.today().isoformat(); out = f"evidence/prefreeze_audit_{today}.md"
head_c = sh("git rev-parse --short HEAD").stdout.strip()
L = [f"# Pre-freeze audit {today}, HEAD {head_c} (scripts/prefreeze_audit.py)", "", "| check | status | detail |", "|---|---|---|"]
L += [f"| {a} | {b} | {c.replace('|', '/')} |" for a, b, c in R]
n = {s: sum(1 for _, x, _ in R if x == s) for s in ("PASS", "REVIEW", "FAIL")}
L += ["", f"PASS {n['PASS']}; REVIEW {n['REVIEW']}; FAIL {n['FAIL']}. The tag waits until FAIL is 0 and every REVIEW is read and answered."]
open(out, "w").write("\n".join(L) + "\n"); print("\n".join(L[2:])); sys.exit(1 if n["FAIL"] else 0)
