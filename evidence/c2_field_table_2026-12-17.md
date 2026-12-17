# c2+ author template: field-for-field table against the first converter's Condition mapping (2026-12-17)

Source of the first converter's mapping: hl7/resource/Condition.yml inside tools/v2fhir/target/v2fhir.jar (LinuxForHealth
hl7v2-fhir-converter 1.0.19), extracted to evidence/c1_Condition_yml_2026-12-17.yml (sha256 7bef4913...). Status code lists:
the first converter's SimpleDataValueResolver looks PRB-14 up in FHIR R4 ConditionClinical and PRB-13 in ConditionVerStatus;
a value not on the list gives no status. Probes: tests/v2_probe_prb_branches (17 messages, 18 Conditions, expectations written
before any run in tests/v2_probe_prb_branches_expected.json); comparison evidence/prb_branch_probes_2026-12-17.txt.
Template versions: v1 2026-12-15 sha256 32e4f368...; v2 2026-12-16 ce2b3909...; v3 2026-12-17 e6e96e69... (pinned).
No defect class edits a PRB field (scripts/inject.py; protocol/injector-spec.md), so the PRB branches below are reached only by
the probes; the table records fidelity to the amendment's "field for field" wording.

| Condition.yml element | first converter reads | v1 | v2 | v3 | probes |
|---|---|---|---|---|---|
| id | generated per run | n/a | n/a | n/a (id from PRB-4, non-substantive) | |
| identifier, visit number | PV1-19.1, else PID-18.1, else MSH-7 | PV1-19 only | PV1-19 only | ✓ | B00 B14 B15 |
| identifier, extID | PRB-4.1 | ✓ | ✓ | ✓ | all |
| category | problem-list-item if PRB-3, else encounter-diagnosis | always problem-list-item | always problem-list-item | ✓ | B00 B08 |
| code | PRB-3 | ✓ | ✓ | ✓ | B00 B08 |
| severity | PRB-26 | missing | missing | ✓ | B12 |
| clinicalStatus | PRB-14.1 on the ConditionClinical list, text PRB-14.2 | lower-cased, any value | lower-cased, any value | ✓ | B00 B02 B04 |
| clinicalStatus resolved | PRB-9 present and PRB-14.1 not on the list | missing | missing | ✓ | B01 B03 B16 |
| verificationStatus | PRB-13.1 on the ConditionVerStatus list, text PRB-13.2 | lower-cased, any value | lower-cased, any value | ✓ | B00 B05 B06 B07 |
| onsetDateTime | PRB-16 | ✓ | ✓ | ✓ | B00 B10 |
| onsetString | PRB-17 when PRB-16 is empty | missing | missing | ✓ | B09 |
| abatementDateTime | PRB-9 | missing | ✓ | ✓ | B01 B03 B04 |
| recordedDate | PRB-2 | ✓ | ✓ | ✓ | B00 B13 |
| extension assertedDate | PRB-7 | missing | missing | ✓ | B11 |
| subject | the bundle's Patient | ✓ | ✓ | ✓ | all |
| encounter | the bundle's Encounter | ✓ | ✓ | ✓ | all |
| evidence | Observation in the PRB group | not mirrored | not mirrored | not mirrored | no OBX in any PPR message (count in the gate evidence) |
| note | NTE-3 | not mirrored | not mirrored | not mirrored | no NTE in any PPR message (count in the gate evidence) |
| asserter, DG1 identifiers, DG1 dates | DG1 only | n/a | n/a | n/a | DG1 is converted by the shipped templates |

Result on the probes (198 fields): v2 differed from the first converter on 11 (B01 B02 B03 B06 B08 B09 B11 B12 B14 B15 B16);
v3 differs on 0. Clean-arm gate on v3: evidence/c2_clean_gate_plus_2026-12-17.txt (both measures identical, 22,481 patients).
Dates use the shipped templates' date call; on an offset-less value it writes the run zone's offset (probes: -05:00 and -04:00
as the first converter). The repeated fall-back hour is resolved one hour apart (evidence/c2_dst_pairs_2026-12-17.txt).
