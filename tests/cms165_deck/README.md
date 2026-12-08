# CMS165FHIR author-authored verification deck

Expected counts derived by the author from CMS165FHIRControllingHighBP-1.0.000.cql. Not CMS-validated.

| case | IPP | DEN | DENEX | NUM | description |
| --- | --- | --- | --- | --- | --- |
| C01_NUMERPass_controlled | 1 | 1 | 0 | 1 | Age 50, HTN since 2024, office visit, single BP panel 128/78 in period |
| C02_NUMERFail_bothHigh | 1 | 1 | 0 | 0 | As C01 but BP 150/95 |
| C03_NUMERFail_systolicOnly | 1 | 1 | 0 | 0 | As C01 but BP 145/80: systolic fails, diastolic passes |
| C04_IPPFail_age17 | 0 | 0 | 0 | 0 | Age 17 at period end; everything else qualifies |
| C05_IPPFail_age86 | 0 | 0 | 0 | 0 | Age 86 at period end; everything else qualifies |
| C06_IPPFail_htnOnsetSecondHalf | 0 | 0 | 0 | 0 | HTN onset 2026-09-01, after the first six months of the period |
| C07_IPPFail_noQualifyingEncounter | 0 | 0 | 0 | 0 | HTN and controlled BP but no qualifying encounter in period |
| C08_NUMERPass_mostRecentDayWins | 1 | 1 | 0 | 1 | BP 150/95 in Feb, then 130/80 in Aug: most recent day controls |
| C09_NUMERPass_lowestSameDay | 1 | 1 | 0 | 1 | Two readings on the most recent day, 150/95 then 135/85: lowest of each component is used |
| C10_NUMERFail_inpatientDayBPIgnored | 1 | 1 | 0 | 0 | Controlled BP taken on an inpatient day is disqualified; the earlier 150/95 office reading governs |
| C11_DENEXPass_pregnancy | 1 | 1 | 1 | 0 | Pregnancy diagnosis active in period; BP controlled but patient is excluded |
| C12_DENEXPass_dialysis | 1 | 1 | 1 | 0 | Dialysis procedure completed before period end |
| C13_DENEXPass_hospiceEncounter | 1 | 1 | 1 | 0 | Hospice encounter overlapping the period |
| C14_DENEXPass_palliativeEncounter | 1 | 1 | 1 | 0 | Palliative care encounter overlapping the period |
| C15_NUMERFail_splitObservations | 1 | 1 | 0 | 0 | STRUCTURE CASE: controlled 130/80 delivered as two separate Observations (8480-6 and 8462-4), no US Core BP panel. The measure reads only the panel form, so numerator is expected 0 |
| C16_NUMERFail_noBP | 1 | 1 | 0 | 0 | Qualifying patient with no blood pressure at all in period |
