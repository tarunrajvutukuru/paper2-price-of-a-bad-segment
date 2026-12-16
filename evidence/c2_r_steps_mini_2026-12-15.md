# Second converter: R steps and mini-arm rehearsal, 2026-12-15 (before the tag)

Arms: c1 = LinuxForHealth converter (clean arm cm5 conventions); c2-shipped = microsoft/FHIR-Converter 5af2dcf shipped templates; c2+ = shipped templates plus the author PPR_PC1 template (sha256 32e4f368..., PROTOCOL pins). Receiver unchanged (stage 0, collapses, rules 1 to 3, 4c tags, 4d side channel); the R steps (scripts/c2_r_steps.py) are the representation steps the receiver needs to read c2 output, specified from the clean mini arm and probes only, each counted per run. Mini arm: pkgs/v2/mini/A, 30 patients, 833 messages (559 PPR^PC1, 209 ADT^A04, 64 ORU^R01, 1 ADT^A01).

## R steps (counts on the mini arm, c2+ / c2-shipped); every step a deterministic function of a named delivered field, mirroring c1
| step | kind | message field read | what | why (difference from c1) | count c2+ | count c2-shipped |
|---|---|---|---|---|---|---|
| R1 | plumbing | none | unwrap {Status, FhirResource}; drop MessageHeader and Provenance; drop batch request | c1 writes a collection bundle of clinical resources only | 833 / 484 | 274 / 484 |
| R2 | restoration | PV1 (the message's visit) | Observation.encounter from the bundle's Encounter when absent | c1 sets it from PV1; CMS165 reads BloodPressure.encounter | 103 | 103 |
| R3 | restoration | DG1, PV1 | DG1 Condition: encounter from Encounter.diagnosis; category encounter-diagnosis | c1 writes both (base specification DG1 default) | 92 / 92 | 92 / 92 |
| R4 | restoration | PV1-4.3 (via rule 2) | Encounter.type placeholder system removed so rule 2 restores PV1-4.3 | c1 writes no system; rule 2 fills it from the message in both arms | 833 | 274 |
| R5 | accounting | MSH-9 | message with no root template recorded as <msg>.error.txt | c1 converts every type in the stream | 0 | 559 (all PPR) |
| R6 | restoration | PV1-45 | Encounter.status in-progress set to finished when PV1-45 is present; otherwise kept | shipped partial sets status by message type (registration = in progress); c1 writes finished from PV1-45 | 210 finished, 0 kept | 210, 0 |
| R7 | restoration | SPM-4 | ORU Observation with no category given laboratory when SPM-4 is present | c1 writes laboratory only with SPM-4; stage 4c tags the lab profile only when a category is present | 25 (A1c ORUs); 78 skipped (BP ORUs, no SPM) | 25; 78 |

Reviewer round 2026-12-15 (independent review): R6 and R7 first written on derived fields (period end present; any ORU) were corrections, not restorations; rewritten on PV1-45 and SPM-4. The 78 skipped are the 39 blood-pressure ORUs (two readings each, no specimen), matching the 39 BP panels rule 1 builds; the 25 are the A1c ORUs.

Determinism: a second c2+ conversion of the mini arm is byte-identical to the first (diff of 833 files: 0). c2 mints no per-run ids or timestamps. Timing reference: 833 messages in 22 to 24 s wall, R steps 1 s.

Injected message types: ADT^A40 (MRG class) is not in the clean stream; the shipped ADT_A40 template exists and reads MRG (checked 2026-12-15). All other classes edit fields inside message types the clean stream carries.

Gate expectation for the full stream (reviewer, accepted): not identity; all four components for both measures reported beside c1, every difference traced to a message-level cause (a type or field the mini arm did not contain) and written down before the tag; the tag waits for an untraced difference. Mini arm contained ADT^A01, ADT^A04, ORU^R01 (with and without SPM), PPR^PC1; it did not contain ADT^A08, ADT^A40 or any other type.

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
