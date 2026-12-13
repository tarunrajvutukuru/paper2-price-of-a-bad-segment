# Gate 2 analogue for CMS122 (freeze-order item 4): independent re-implementation, 2026-12-13

scripts/reimpl_cms122.py, written from the CMS122FHIR v1.0.000 specification text and its helper libraries (Hospice 6.18, PalliativeCare 1.18,
AdvancedIllnessandFrailty 1.27, Status 1.15, QICoreCommon 4.0), value sets from pkgs/cms122_ecqm-fhir-update-2025.json, input pkgs/synthea/tag_all
(22,481 tagged Synthea-direct bundles), no CQL engine. Engine reference: results/raw/score_direct_cms122_all/per_patient.json (fqm-execution 1.8.6).

Result: patients 22,481; IPP 1433 DEN 1433 DENEX 34 NUM 343; routes no-result 0 / elevated 2 / no-record 341.
Engine: 1433 / 1433 / 34 / 343; routes 0 / 2 / 341. Per-patient comparison (scripts/compare_reimpl.py): identical 22,481; differing 0.
Output: results/reimpl_cms122_direct.csv (per patient, with the three numerator routes).
Conventions matched to the engine and stated in the script: UTC measurement period; day-precision overlap for prevalenceInterval; a null value
sorts first so a most-recent-day assessment without a value is the "lowest" and fires route 1; frailty rule for CMS122 is age 66 or older with
advanced illness or dementia medication (not CMS165's 66 to 80 / 81 split).
