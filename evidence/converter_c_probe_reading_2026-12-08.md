# C probe, first half: second converter's templates read from source (microsoft/FHIR-Converter, main at commit 5af2dcf, 2026-11-06)

Read, not run. The run half (probe messages through the second converter's own runtime) is a session 8 item; nothing below is a result until then.
Files read: data/Templates/Hl7v2/Resource/_Procedure.liquid, _Encounter.liquid, _Condition.liquid, _Observation.liquid; CodeSystem/CodeSystem.json;
ADT_A01.liquid; DFT_P03.liquid; the message template directory listing.

| behaviour | LinuxForHealth 1.0.19 (probed, source read) | Microsoft FHIR-Converter (template reading) |
| --- | --- | --- |
| PR1 -> Procedure | identifier, status unknown, subject; no code, no date | code from PR1-3 (CNE), performedDateTime from PR1-5, category from PR1-6, status unknown (entered-in-error if PR1-20 = D); FT1-25 charge lines also -> Procedure.code (DFT_P03) |
| PV1-4 -> Encounter.type | code without system (verified) | CWE CodeableConcept via a table-0007 mapping; system from the CWE triplet expected to survive (to run) |
| DG1 -> Condition | code, onset; no clinicalStatus (verified) | code (CWE), onsetDateTime from DG1-5; no clinicalStatus line seen |
| CPT code-system name | CPTM only (C4 -> urn:id:C4) | C4 only (CPTM not in CodeSystem.json) |
| RxNorm name | v3-rxNorm only (RXNORM -> urn:id) | RXNORM only (v3-rxNorm not mapped) |
| I10 | http://hl7.org/fhir/sid/icd-10-cm | http://hl7.org/fhir/sid/icd-10 (VSAC's ICD-10-CM sets would not match; to run) |
| SCT, LN, NDC | map correctly | map correctly |
| OMG^O19, SIU, REF, DFT with FT1 | unsupported / FT1 dropped | templates present |
| ORU -> ServiceRequest per OBR | yes (verified) | to run |

Reading: the two converters recognise disjoint spellings of the CPT and RxNorm code-system names, so a single correctly coded message cannot be
read correctly by both; and the two structural losses of the v2 route found so far (encounter-type system, procedure code and date) are
converter-specific, not properties of HL7 v2. Per the independent review's pre-logged rule (2026-12-08): the converters differ on PR1 (certain)
and very likely on PV1-4, so the second converter arm (H5) moves up the cut order; recorded before the run half.

Consequence for the A/D decision: a receiver-side PR1 mapping (option A, stage 4b rule 3) emulates a behaviour that exists in a published
converter, which is what the review said would make A defensible, provided rule 3 populates only elements the V2-to-FHIR IG maps from fields
present in the message and uses no fixed value but the IG's own. The decision itself is the author's and is taken after the run half.
