# Candidate references (first pass by the independent reviewer chat, 2026-12-15; NOT verified)

Rule: nothing here enters a draft. Each row moves to verified.md only after the author opens the source (full text where free), confirms the
claim in "what it shows", and stamps it. The reviewer resolved every DOI against Crossref and PubMed and read abstracts only; none retracted.
Pew 2018 and ONC 2014 are reports without DOIs (cite by URL and access date). The pediatric-asthma robustness-under-data-loss lead was not
found and is dropped unless a citation turns up.

| key | citation | DOI | reviewer status | what it shows (reviewer's one line, to be confirmed) | where it belongs | author stamp |
|---|---|---|---|---|---|---|
| Johnson 2017 | Johnson SG, Speedie S, Simon G, Kumar V, Westra BL. Appl Clin Inform 2017;8(4):1012-1021 | 10.4338/ACI-2017-03-RA-0042 | abstract read; free in PMC5802305 | Synthetic degradation of EHR data quality for one eMeasure (CMS178) inside one EHR; about 1% quality loss gives about 1 to 1.2% more missing events, linear | closest prior work; Discussion comparison | |
| Kern 2013 | Kern LM, Malhotra S, Barron Y, et al. Ann Intern Med 2013;158(2):77-83 | 10.7326/0003-4819-158-2-201301150-00001 | abstract read; TRAP: Crossref top hit is the 2013 letter (10.7326/0003-4819-159-1-201307020-00018), stamp the article | Electronic vs manual: sensitivity 46 to 98%, specificity 62 to 97% across 12 MU measures; numerator only | Introduction | |
| Parsons 2012 | Parsons A, McCullough C, Wang J, Shih S. J Am Med Inform Assoc 2012;19(4):604-609 | 10.1136/amiajnl-2011-000557 | abstract read; PMC3384112 | 4,081 charts, 57 practices: EHR-derived measures undercount vs manual review; workflow and documentation drive it | Introduction | |
| Chan 2010 | Chan KS, Fowles JB, Weiner JP. Med Care Res Rev 2010;67(5):503-527 | 10.1177/1077558709359007 | abstract read | Review of 35 EHR data-quality studies for quality measurement; accuracy 66%, completeness 57%, comparability 23% of studies | Introduction | |
| Weiskopf 2013 | Weiskopf NG, Weng C. J Am Med Inform Assoc 2013;20(1):144-151 | 10.1136/amiajnl-2011-000681 | abstract read; PMC3555312 | Five DQ dimensions and seven assessment methods | Methods: defect-class taxonomy beside Kahn 2016 | |
| Kahn 2016 | Kahn MG, Callahan TJ, Barnard J, et al. EGEMS 2016;4(1):1244 | 10.13063/2327-9214.1244 | stamped for Paper 1; re-open for Paper 2 | Harmonized DQ framework: conformance, completeness, plausibility | Methods: class mapping | |
| Lin 2011 | Lin MC, Vreeman DJ, McDonald CJ, Huff SM. Methods Inf Med 2011;50(2):105-114 | 10.3414/ME09-01-0072 | abstract read; PMC3034110 | Local lab code to LOINC mapping coverage 0.44 to 0.79 across three institutions | code-system swap class realism | |
| Vreeman 2010 | Vreeman DJ, McDonald CJ, Huff SM. Int J Funct Inform Personal Med 2010 | 10.1504/ijfipm.2010.040211 | not read | LOINC overview | optional; Lin 2011 preferred | |
| Dixon 2013 (PHR) | Dixon BE, Siegel JA, Oemig TV, Grannis SJ. Public Health Rep 2013;128(6):546-553 | 10.1177/003335491312800614 | abstract read; PMC3804098 | 7M ELR messages, two states: field completeness 6 to 89%; HIE enrichment raised completeness 2 to 25 points | Introduction: message-level data quality on real feeds; null class realism | |
| Dixon 2013 (framework) | Dixon BE, Rosenman M, Xia Y, Grannis SJ. Stud Health Technol Inform 2013;192:884-888 | 10.3233/978-1-61499-289-9-884 | not read | Framework for monitoring HIE data quality | optional | |
| D'Amore 2021 | D'Amore JD, McCrary LK, Denson J, et al. J Am Med Inform Assoc 2021;28(7):1534-1542 | 10.1093/jamia/ocab039 | abstract read; PMC8279795; this is the "2021 JAMIA HIE" lead | Kansas HIE, 5,300 patients, 14 ambulatory measures: 15% of 12,994 calculations changed when HIE data added, 19% of patients affected | Introduction: aggregating receivers compute measures from feeds; motivates the ACO receiver | |
| Schorer 2022 | Schorer AE, Moldwin R, Koskimaki J, et al. JCO Clin Cancer Inform 2022;6:e2100128 | 10.1200/CCI.21.00128 | abstract read; PMC9848533; has a published correction, open it before citing a number | 63 practices, 8 EHR vendors: only 2 of 19 oncology MIPS CQMs computable for more than 1% of patients | structural computability precedent (arm B, structural rows) | |
| Holmgren 2021 | Holmgren AJ, Kuznetsova M, Classen D, Bates DW. J Am Med Inform Assoc 2021;28(10):2101-2107 | 10.1093/jamia/ocab120 | abstract read; PMC8449606 | Hospital quality performance by EHR vendor: vendor explains 1.2 to 7.6% of variation | weaker fit; counterpoint only | |
| Garrido 2014 | Garrido T, Kumar S, Lekas J, et al. J Am Med Inform Assoc 2014;21(1):181-184 | 10.1136/amiajnl-2013-001789 | abstract read | Kaiser automated 6 of 13 Joint Commission measure sets | background; optional | |
| Kanger 2014 | Kanger C, Brown L, Mukherjee S, et al. EGEMS 2014;2(3):1102 | 10.13063/2327-9214.1102 | abstract read | Safety-net community: distrust in EHR-generated measures; standardization reduced reporting errors | background; optional | |
| Roth 2009 | Roth CP, Lim YW, Pevnick JM, Asch SM, McGlynn EA. Am J Med Qual 2009 | 10.1177/1062860609336627 | not read | Challenges of measuring quality from the EHR | background; optional | |
| Hripcsak 2013 | Hripcsak G, Albers DJ. J Am Med Inform Assoc 2013;20(1):117-121 | 10.1136/amiajnl-2012-001145 | not read | EHR data reflect the healthcare process, not only patient state | Discussion; optional | |
| Lin 2023 | Lin AM, Schwab A, Abolhassni R, Winkler S. Stud Health Technol Inform 2023;301:12-17 | 10.3233/SHTI230004 | abstract read | Proof of concept: authoring and evaluating a CQL-on-FHIR measure with open-source tools | Methods: dQM execution precedent; minor | |
| Pew 2018 | Pew Charitable Trusts, patient matching report (2018) | none (URL, access date) | to locate | patient matching error rates | identity classes realism | |
| ONC 2014 | ONC patient identification and matching final report (2014) | none (URL, access date) | to locate | matching practices and error sources | identity classes realism | |

Stamping order suggested by weight in the paper: Johnson 2017, D'Amore 2021, Kern 2013 (the article), Schorer 2022 (with its correction),
Dixon 2013 (PHR), Lin 2011, Weiskopf 2013, Parsons 2012, Chan 2010, then the optional rows only if cited.
