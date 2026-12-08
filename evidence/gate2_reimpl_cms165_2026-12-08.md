# Gate 2: independent re-implementation of the CMS165FHIR v1.0.000 populations (2026-12-08)

Method: scripts/reimpl_cms165.py, plain Python, no CQL engine. Every population rule transcribed from the measure's published human-readable
specification (pkgs/cms165/CMS165FHIR-v1.0.000-FHIR.html, population criteria, with the Status, QICoreCommon and library definitions it cites;
each rule carries its source in a comment). Value-set membership from the expanded bundle pkgs/cms165_ecqm-fhir-update-2025.json (33 value sets)
plus the four direct-reference LOINC codes declared in the CQL (45755-6, 98181-1, 71802-3, 71007-9). Input: the same tagged Synthea bundles the
engine scored (pkgs/synthea/tag_all). Conventions matched to the engine: measurement period in UTC; "day of" on the UTC date.

Result (results/raw/reimpl_cms165_direct.csv; scripts/compare_reimpl.py against results/raw/score_direct_cms165_all/per_patient.json):
  re-implementation IPP 2513 DEN 2513 DENEX 245 NUM 1470; engine IPP 2513 DEN 2513 DENEX 245 NUM 1470; 22,481 of 22,481 patients identical.
  Run time 71 s.

Gate 2: PASS. Caveats stated: (1) independent of the engine, not of stage 4c tagging: the BP retrieve uses the us-core-blood-pressure profile tag
and the Condition retrieves use category, as the engine's QI-Core retrieves do; (2) the UTC period convention is the engine's, applied knowingly;
(3) the logic is CMS's, transcribed from its specification text, so this tests the engine's evaluation, not the measure's design;
(4) written by the author's mentor in the author's project; a reviewer can re-run it from the repo in about a minute.
