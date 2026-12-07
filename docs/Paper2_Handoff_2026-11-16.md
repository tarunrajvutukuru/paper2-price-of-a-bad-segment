# Handoff — Paper 2: "The Price of a Bad Segment"

Prepared 2026-11-16 (late session, US Eastern; some GitHub timestamps show 2026-11-17 UTC). Author: Tarun Raj Vutukuru, Independent Researcher, Fairfax, VA. Personal equipment and accounts only; public and synthetic data only. This document is the complete state of the project: decisions, evidence, artifacts, open items, and where every final text lives. Facts below marked "verified" were observed in run output or opened sources; anything inferred is flagged.

---

## 1. Project identity

- Project name: **The Price of a Bad Segment** (manuscript title decided after results; candidate title on file: "From HL7 Data Defects to Quality-Measure Bias: A Reproducible Evaluation of FHIR-Based Measurement and Modeled MIPS Scoring Consequences").
- Question: how many MIPS quality points, and modeled dollars, does a specific realistic data-quality defect cost or add, as a function of defect class, severity, pipeline layer, and measure type?
- Status: **feasibility testing complete; study NOT started; nothing frozen.** Go/no-go decision is with Tarun after reading the handout. Mentor verdict given in chat: GO, with bidirectional-bias framing promoted to center; expectation set at "solid, honest, well-timed niche contribution."
- Deadline: reproducible repo + report draft by **Nov 30, 2026**. Journal submission after Nov 30.

## 2. Where every final text lives

| Artifact | Location | Status |
|---|---|---|
| Proposal v1.5 (authoritative working protocol) | Claude Doc, project doc id 5a69a065-ace3-4c6f-899a-d1ab23d45ced, artifact https://claude.ai/artifact/CAYVWbfvQEHYGSGrRD15kY (rev 23 at handoff) | Living doc; becomes OSF protocol text at freeze |
| Proposal v1.4 PDF export (pre-v1.5) | Paper2 folder / chat download: Price_of_a_Bad_Segment_Proposal_v1.4.pdf (11 pages) | Snapshot; v1.5 additions (Paper 1 process rules) not re-exported |
| Brief v0.1 (12-section kickoff brief) | repo: Paper2_brief_v0.1.docx, commit 4dd4b6b | Committed |
| Project handout (go/no-go reading, 6 pages, 8 sections) | repo: Paper2_Project_Handout.docx, commit 338a425 | Committed |
| Day-0 files | repo: PROTOCOL.md (pointer, not frozen), decisions-log.md, references/verified.md (empty — nothing stamped yet), numbers-registry.md (empty) | Committed |
| Decisive check 1 evidence | repo: evidence/decisive_check1_result.txt, evidence/vs_cms2.txt, evidence/valuesets_downloaded_2026-11-16.txt | Committed |

## 3. Repository

- GitHub: **tarunrajvutukuru/paper2-price-of-a-bad-segment**, private, branch main. Account login verified via `gh api user` = tarunrajvutukuru (keyring label still shows old handle TARUNRAJ-AI; same account, renamed).
- Local: ~/Desktop/Paper2-price-of-a-bad-segment (stray duplicates ~/Desktop/Paper- and the earlier ~/Desktop/Paper2-bad-segment: Paper- deleted after inspection; Paper2-bad-segment, commit 88ec898, still on disk — delete or ignore).
- Commit history (oldest first): ea5ba1f repo scaffold (first push server timestamp 2026-11-17T02:39:39Z) · 857087f Day-0 scaffolding · 4dd4b6b Brief v0.1 · cbe0481 Day-0 scaffolding re-run (duplicate content; harmless under no-amend rule) · 2209ca8 dedupe .gitignore · 338a425 handout + decisive check 1 evidence.
- .gitignore covers: .DS_Store, node_modules/, data/raw/, output/, *.log, .env, *apikey*, *api_key*, __pycache__/, *.pyc, .venv/, venv/, pkgs/.
- Git conventions (in PROTOCOL.md): one commit per step; no amend; no force-push; tags never moved — a wrong tag gets a new name.

## 4. Design (frozen-scope content of Proposal v1.5)

Pipeline: Synthea (FHIR R4) → own FHIR→v2 generator (documented lossy) → defect injector (v2 layer) → LinuxForHealth hl7v2-fhir-converter **1.0.19** (third-party, pinned) → FHIR → fqm-execution running **CMS2FHIR-v1.0.000** and **CMS165FHIR-v1.0.000** with VSAC value sets → rates → 2026 benchmark deciles → points → modeled dollars (statutory + historically realized, 3 practice sizes).

- Measures: Quality ID 134 / CMS2FHIR (depression screening; event-based) and CMS165FHIR (controlling high BP; value-and-timing). Measure 370 dropped Nov 4 on KT1 evidence (0 depression Conditions in default Synthea). QDM editions (CMS2v15, CMS165v14) are not executable on fqm-execution — reference only.
- Defect classes (5): timezone shift PV1-44/OBX-14 with sub-conditions (a) wrong tz (b) absent tz + converter default (observed in KT2: +08:00 silently applied); code-system swap OBX-3; null/truncated OBX-5; missing DOB PID-7; duplicate merge/split A34/A40 + PID-3 (**pre-named cut if schedule slips**).
- Severities: 1% / 5% / 20%. Seeds: 5 per condition, pre-registered; **2 are holdout seeds, not generated until the confirmatory stage**.
- Hypotheses: H1 signed order-of-magnitude differences, component-level (num/denom/exclusion) primary, bidirectional bias; H2 fan-out as mediator; H3 same rate-delta priced across 3 collection-type benchmark tables (pricing only).
- Output tiers (never conflated): observed / modeled MIPS / illustrative dollars; never "actual lost revenue" (PY2026 pays 2028).
- Honesty controls in v1.5: OSF pre-registration; documented lit search at freeze; round-trip fidelity control (clean round-trip vs source Synthea, quantifies baseline loss); third-party converter; identical path + no-change controls; requirements-coverage gate with frozen <50% → narrow-title rule; QPP validation of clean rates; fixed seeds + public code.
- Paper 1 process rules (v1.5 new section): freeze includes analysis code (no reported number from untagged script); end-to-end dry run before tagging; push-before-generate + committed run log; holdout seeds; analyses labeled at birth (prespecified/exploratory/post hoc); assertion cross-checks that fail the build; exclusive-and-summing categories; subgroups before claims; numbers first, unrounded thresholds, assumptions stated; one context-free referee pass with pre-agreed pass mark; COI wording settled before first submission.

## 5. Evidence log (what is verified, with dates)

| Date | Result |
|---|---|
| Oct 30 | fqm-execution reproduced EXM130 connectathon expected results exactly (engine executes eCQMs correctly). |
| Nov 4 (KT1) | Synthea density: 2,309 PHQ-2 observations across 292/339 patients (Measure 134 rich); 60 hypertensives, median 13 BP panels (CMS165 viable); Measure 370: 0 depression Conditions → dropped. |
| Nov 4 (KT2) | Converter 1.0.19 converts ORU_R01 correctly (LOINC codes/values intact); silently applied +08:00 default to timezone-less OBX-14 (finding; ZoneId must be pinned). DG1 (ADT_A01) and PRB (PPR_PC1) both produce Condition with ICD-10-CM. |
| Nov 6 (smoke test, sandbox) | Both dQM zips are complete MADiE exports (CMS2: 1 Measure + 5 Libraries; CMS165: 1 Measure + 10 Libraries; zero ValueSets). fqm-execution 1.4.1 fully loads both (dataRequirements end to end). Calculation blocked solely on VSAC terminology: CMS2 needs 12 value sets (11 in dataRequirements + 2.16.840.1.113883.3.526.3.1007 at run time), CMS165 needs 30; all cts.nlm.nih.gov. Official test cases ship expected MeasureReports (built-in harness). |
| Nov 6 | UMLS license requested and approved same day (NLM email 17:38). API key later verified working: UTS 200, VSAC 200. |
| Nov 16 | Laptop environment: Node v26.13.1, fqm-execution **1.8.6** via Homebrew. All 12 CMS2 value sets downloaded via curl (https + redirects; python.org Python lacks SSL certs — use curl for downloads). Versions recorded in evidence/ (e.g. 3.600.1916 v20210220 codes=133; 3.67.1.101.1.128 v20240214 codes=148; 114222.4.11.3591 v20250419 codes=125; full list in repo). Local bundle cms2_with_vs.json built (measure + 12 expanded ValueSets; no key needed at run time). |
| Nov 16 (**DECISIVE CHECK 1: PASSED**) | **35 of 36 official CMS2FHIR test cases match CMS expected population results exactly** (fqm-execution 1.8.6, local value sets, per-case measurement periods from each test's own MeasureReport). |

The one DIFF: `CMS2FHIR-v1.0.000-NUMERPass-12yoPosAdolDepScreenandFollowUpProcedure.json` — numerator expected 1, got 0. Hypothesis only (unverified): value-set-version or engine-version nuance (downloaded expansions are current versions, not necessarily the versions the test cases were authored against). Diagnose before freeze.

## 6. Data sources and tools (pinned)

- Synthea jar: github.com/synthetichealth/synthea/releases/latest/download/synthea-with-dependencies.jar (KT1 used seed 42, 339 patients).
- LinuxForHealth hl7v2-fhir-converter 1.0.19 (Maven).
- fqm-execution: github.com/projecttacoma/fqm-execution. Sandbox tests 1.4.1; laptop 1.8.6 — **version pin is an open item**.
- dQM packages + test cases (ONC tracker CQM-8399, https://oncprojectracking.healthit.gov/support/browse/CQM-8399): attachments /secure/attachment/101111/CMS2FHIR-v1.0.000-FHIR.zip · /100849/CMS165FHIR-v1.0.000-FHIR.zip · /100872/_FHIR-TestCases-Example-CMS2FHIR-v1.0.000.zip. Draft public-comment packages; FHIR dQMs are not an approved 2026 MIPS reporting mechanism (stated limitation; all scoring modeled).
- VSAC via https://cts.nlm.nih.gov/fhir/ValueSet/<oid>/$expand with Basic auth apikey:<key>. Key stored at ~/.vsac_key (chmod 600, outside repo). UMLS obligation: annual report every January or the account is terminated (calendar it).
- 2026 MIPS Quality Benchmark ZIP (qpp.cms.gov Resource Library) and QPP Experience PUFs (data.cms.gov) — download status on laptop unconfirmed.
- HL7 V2-to-FHIR IG STU 1 v1.0.0 — mapping reference for the generator.

## 7. References

- **Verified (opened in chat, must still be stamped into references/verified.md before citing):** Johnson SG et al., "Quantifying the Effect of Data Quality on the Validity of an eMeasure," Appl Clin Inform 2017;8(4):1012–1021, DOI 10.4338/ACI-2017-03-RA-0042. Closest prior work: synthetic degradation vs one eMeasure inside a single EHR; no interoperability layer, no FHIR, no payment modeling. Direct comparison mandatory.
- **Unverified (relayed by external reviews; confirm or discard in formal lit pass):** a 2021 JAMIA HIE data-completeness study ("~15% of calculations changed"); a pediatric asthma quality-indicator robustness-under-data-loss study.
- Standing rule: no "first-ever" claims; contribution = cross-layer chain + bidirectional component-level bias + modeled pricing. references/verified.md is empty; nothing may be cited until stamped.

## 8. Open items (the whole remaining critical path)

1. Diagnose the 1/36 DIFF case (before freeze).
2. CMS165FHIR: download its 30 value sets, build bundle, run its official test cases (same method; expected mechanical).
3. Pin fqm-execution version (1.8.6 vs 1.4.1) and re-verify at the pin.
4. Requirements-coverage matrix (named gate; <50% rule frozen).
5. Formal documented literature pass (saved queries + dates) incl. the two unverified citations.
6. Tarun's six one-sentence understanding answers (why 370 dropped · why third-party converter · what fan-out measures · why dual dollar figures · what the coverage rule does · why FHIR editions not CMS2v15), then OSF protocol written in his own words from v1.5 → freeze + tag (dry-run from fresh clone first; push before generating).
7. Employment IP/moonlighting clause check before the repo goes public.
8. Commit cms2_with_vs.json build script as a repo script (current value-set work lives under pkgs/, which is gitignored; only evidence/ lists are committed).
9. Housekeeping: delete ~/Desktop/Paper2-bad-segment; optional `brew upgrade gh`.
10. After freeze, per v1.5 timeline: power calc sizes Synthea run → clean pipeline → traced defect rehearsal with no-change control → experiments (5×3×2, 5 seeds) → pricing → Nov 25–30 package (Zenodo DOI, defect price list, fan-out table, report draft). Venue: JAMIA Open → Applied Clinical Informatics → JMIR family; medRxiv on submission day.

## 9. Session context worth keeping

- Related but separate project: Paper 3 (hospital-first FHIR endpoint resolvability) is **parked**; pilot complete (national identifier-direct baseline 45.4–45.5% of 4,456 hospitals; 3-state funnel VA 82% / MD 84% / MT 88%; validation worksheet built). Info-request email sent to lanternproject@hhs.gov; reply pending.
- Terminal workflow that works for Tarun: blocks start `clear && printf '\033[3J'`, print `===== BLOCK N START/END =====` with `---- [k] ----` part labels; he copies Cmd+A/Cmd+C from a fresh window. zsh needs `setopt interactive_comments` for # lines. python.org Python cannot do HTTPS (no certs) — download with curl, parse with Python offline.
- Checkpoint protocol: CHECKPOINT updates at gates. Passed: 1 repo live · 2 brief + scaffolding · 3 decisive check 1. Next: CMS165 verified → lit pass → freeze.
- Go/no-go discussion (sceptic + mentor) is in chat, summarized in the handout section 5; decision word expected at next session open: GO / NO-GO / questions.
