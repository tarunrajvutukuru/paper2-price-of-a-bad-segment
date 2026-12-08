# Test cases: cms165_engine_smoke

2026-12-07 cms165_engine_smoke: 0 of 3 test cases MATCH (bundle pkgs/cms165_ecqm-fhir-update-2025.json; engine cmd: fqm-execution)

| case | result | detail |
| --- | --- | --- |
| CMS2FHIR-v1.0.000-DENEXCEPPass-AdolescentMedicalReasonForNoDepressionScreenAge17 | DIFF | initial-population: exp 1 got 0; denominator: exp 1 got 0; denominator-exception: exp 1 got absent |
| CMS2FHIR-v1.0.000-DENEXCEPPass-AdultMedicalReasonForNoDepressionScreenAge18 | DIFF | initial-population: exp 1 got 0; denominator: exp 1 got 0; denominator-exception: exp 1 got absent |
| CMS2FHIR-v1.0.000-DENEXPass-AdultHistoryOfBipolarActive | DIFF | initial-population: exp 1 got 0; denominator: exp 1 got 0; denominator-exclusion: exp 1 got 0; denominator-exception: exp 0 got absent |
