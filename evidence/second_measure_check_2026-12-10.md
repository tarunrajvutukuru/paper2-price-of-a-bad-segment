# Second measure check (2026-12-10): CMS2 has no truth column on this population; CMS122 and CMS138 density

Scans over the pinned trimmed population (pkgs/synthea/trim_all, 22,481 records), code sets from the CMS2 bundle and the resources themselves.

CMS2FHIR v1.0.000 (depression screening and follow-up). The measure's numerator reads only Observation 73832-8 / 73831-0 with value SNOMED
428181000124104 (positive) or 428171000124102 (negative); it never reads a PHQ score (pkgs/cms2/cql/CMS2FHIRPCSDepScreenAndFollowUp-1.0.000.cql,
codes at lines 25 to 29; definitions at lines 115 to 193). In the population: coded screening-result observations 0; PHQ-2 score observations
54,396 (16,174 patients) and PHQ-9 3,223 (2,632 patients), all valueQuantity; follow-up procedures in the measure's sets 867 (95 patients);
depression medications 159 (142 patients); screening-eligible encounters in 19,919 patients. Synthea-direct CMS2 numerator is therefore 0, and the
pipeline may not derive an interpretation from a score (stage 4b rule: never infer a fact). Recorded as a limitation of the source (one sentence),
not a result row: Synthea stores the PHQ score but never the coded interpretation the measure reads.

Candidates (native data, no augmentation):
| measure | native data | numerator route |
| --- | --- | --- |
| CMS122FHIR (Diabetes: Glycemic Status Assessment > 9%) | HbA1c 4548-4: 58,947 results in 8,815 patients | OBX result; inverse polarity: missing or unreadable result counts as poor control (rate up) |
| CMS138FHIR (Tobacco Use: Screening and Cessation) | 72166-2 status: 93,233 observations in 22,462 patients (never 70,928; ex 22,044; daily 261); cessation: 149 patients with a nicotine patch prescription, 0 counselling procedures | OBX coded result (screening); cessation branch thin |
| CMS130FHIR (colorectal screening) | colonoscopy 3,030 patients | Procedure: side channel only under option D; nothing to inject; poor fit |

Package availability (ONC tracker CQM-8399, opened 2026-12-10; to be stamped by the author): CMS122FHIR-v1.0.000-FHIR.zip and CMS138FHIR-v1.0.000-FHIR.zip
are attached to the ticket; both measures are components of the pinned manifest ecqm-fhir-update-2025 (canonicals
https://madie.cms.gov/Measure/CMS122FHIRDiabetesAssessGT9Pct|1.0.000 and https://madie.cms.gov/Measure/CMS138FHIRTobaccoScrnCessation|1.0.000).
Noted for the package read: CMS122's FHIR title is "Glycemic Status Assessment" (may read a glucose management indicator as well as HbA1c);
a public comment on the ticket says its use of ConditionEncounterDiagnosis deviates from the QDM "Diagnosis" element. Profile declarations
(FHIR 4.0.1, QI-Core 6.0.0) to be verified from the zips before either enters the protocol.

Reviewer position received 2026-12-10 (independent chat): B (CMS122) as the second measure, C (CMS138) as the conditional third replacing
CMS130, A (augment the source) rejected; "two measure types" becomes "two polarities on one route" and must be stated; H3 gains an inverse
benchmark table (same rate delta, opposite sign in points) to be prespecified; predicted direction on CMS122 is "up" for single-reading patients
and "mixed" otherwise, reported by stratum; gates before CMS122 enters: package at the same QI-Core version, value sets expand under the pinned
manifest, official test cases pass or an independent re-implementation matches; APP Plus membership of Quality ID 001 in the PFS stamp.
