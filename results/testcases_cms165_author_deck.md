# Test cases: cms165_author_deck

2026-12-07 cms165_author_deck: 16 of 16 test cases MATCH (bundle pkgs/cms165_ecqm-fhir-update-2025.json; engine cmd: fqm-execution)

| case | result | detail |
| --- | --- | --- |
| C01_NUMERPass_controlled | MATCH |  |
| C02_NUMERFail_bothHigh | MATCH |  |
| C03_NUMERFail_systolicOnly | MATCH |  |
| C04_IPPFail_age17 | MATCH |  |
| C05_IPPFail_age86 | MATCH |  |
| C06_IPPFail_htnOnsetSecondHalf | MATCH |  |
| C07_IPPFail_noQualifyingEncounter | MATCH |  |
| C08_NUMERPass_mostRecentDayWins | MATCH |  |
| C09_NUMERPass_lowestSameDay | MATCH |  |
| C10_NUMERFail_inpatientDayBPIgnored | MATCH |  |
| C11_DENEXPass_pregnancy | MATCH |  |
| C12_DENEXPass_dialysis | MATCH |  |
| C13_DENEXPass_hospiceEncounter | MATCH |  |
| C14_DENEXPass_palliativeEncounter | MATCH |  |
| C15_NUMERFail_splitObservations | MATCH |  |
| C16_NUMERFail_noBP | MATCH |  |
