# Second converter: R steps and mini-arm rehearsal, 2026-12-15 (before the tag)

Arms: c1 = LinuxForHealth converter (clean arm cm5 conventions); c2-shipped = microsoft/FHIR-Converter 5af2dcf shipped templates; c2+ = shipped templates plus the author PPR_PC1 template (sha256 32e4f368..., PROTOCOL pins). Receiver unchanged (stage 0, collapses, rules 1 to 3, 4c tags, 4d side channel); the R steps (scripts/c2_r_steps.py) are the representation steps the receiver needs to read c2 output, specified from the clean mini arm and probes only, each counted per run. Mini arm: pkgs/v2/mini/A, 30 patients, 833 messages (559 PPR^PC1, 209 ADT^A04, 64 ORU^R01, 1 ADT^A01).

## R steps (counts on the mini arm, c2+ / c2-shipped)
| step | what | why (difference from c1) | count c2+ | count c2-shipped |
|---|---|---|---|---|
| R1 | unwrap {Status, FhirResource}; drop MessageHeader and Provenance; drop batch request | c1 writes a collection bundle of clinical resources only | 833 / 484 | 274 / 484 |
| R2 | Observation.encounter from the bundle's Encounter when absent | c1 sets it from PV1; CMS165 reads BloodPressure.encounter | 103 | 103 |
| R3 | DG1 Condition: encounter from Encounter.diagnosis; category encounter-diagnosis | c1 writes both (base specification DG1 default) | 92 / 92 | 92 / 92 |
| R4 | Encounter.type placeholder system (…/CodeSystem/SCT) removed so rule 2 restores PV1-4.3 | c1 writes no system; rule 2 fills it from the message in both arms | 833 | 274 |
| R5 | message with no root template recorded as <msg>.error.txt | c1 converts every type in the stream | 0 | 559 (all PPR) |
| R6 | Encounter.status in-progress with a period end set to finished | shipped partial sets status by message type (registration = in progress); c1 writes finished from PV1-45 | 210 (all 2026 visits) | 210 |
| R7 | ORU Observation with no category given category laboratory | c1 writes laboratory for every OBX in an ORU; stage 4c tags the lab profile only when a category is present | 103 | 103 |

Found in order on the mini arm: R1 to R5 from the output shape (evidence/converter_c2_shape_2026-12-15.md); R6 after both measures scored IPP 0 (all 210 encounters of 2026 in-progress); R7 after CMS122's numerator differed by one (identical A1c values, no category, no profile).

## Mini-arm scores (30 patients, measurement period 2026)
| measure | arm | IPP | DEN | DENEX | NUM | rate |
|---|---|---|---|---|---|---|
| CMS165 | c1 | 2 | 2 | 0 | 2 | 1.0 |
| CMS165 | c2+ | 2 | 2 | 0 | 2 | 1.0 |
| CMS165 | c2-shipped | 0 | 0 | 0 | 0 | none |
| CMS122 | c1 | 1 | 1 | 0 | 0 | 0.0 |
| CMS122 | c2+ | 1 | 1 | 0 | 0 | 0.0 |
| CMS122 | c2-shipped | 0 | 0 | 0 | 0 | none |

Receiver counts: c2+ rule 3 applied to 559 Conditions (one per PRB), convert errors 0, 30 of 30 patients grouped; c2-shipped rule 3 applied 0, convert errors 559, 24 of 30 patients grouped (6 patients have PPR messages only and so no Patient resource at all). The runner's round-trip line reads FAIL for c2-shipped because stage 0 cannot equal the inverse when 559 converted files are absent; that is the structural row's signature, not a defect.

Timing: c2+ conversion of 833 messages 22 s wall; R steps 1 s; receiver and scoring under 10 s.
