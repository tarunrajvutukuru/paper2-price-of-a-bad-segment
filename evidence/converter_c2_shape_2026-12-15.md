# Second converter (c2) output shape and structural facts, observed 2026-12-15 before the tag

Converter: microsoft/FHIR-Converter 5af2dcf, CLI 1.0.0+5af2dcf7, .NET SDK 8.0.428, runtime 8.0.34 (PROTOCOL pins). Mini arm pkgs/v2/mini/A (833 messages: 559 PPR^PC1, 209 ADT^A04, 64 ORU^R01, 1 ADT^A01).

Templates: 916 files, directory sha256 prefix b1abbd0fb1651482. PPR_PC1 absent; no PRB handling anywhere. ADT_A04 maps DG1 (present in 13 of 50 A04 messages sampled).

Timing: shipped types, 274 messages in 7 s wall including .NET startup (ADT_A04 209 in 4 s, ORU_R01 64 in 3 s, ADT_A01 1 in 0 s); projection for the full stream 1.5 to 3.5 h per conversion.

Output shape (per message): JSON wrapper {"Status":"OK","FhirResource":{Bundle}}; Bundle type batch, timestamp from MSH-7, identifier from MSH-10, id minted per run; entries: MessageHeader, Provenance, Organization (x2), Patient, Location, Encounter, then clinical resources; fullUrl urn:uuid:<id>; references as Patient/<id>; ids minted per run (not reproducible byte for byte, as with c1).

Structural differences from c1 relevant to the receiver and the measures:
1. Observation carries subject only; no encounter reference even when the ORU has PV1. CMS165 reads BloodPressure.encounter.getEncounter().class; without a receiver link from Observation to the Encounter in its own bundle, every c2 numerator is zero for a reason unrelated to any defect.
2. Condition from DG1 carries code (SNOMED), onsetDateTime (set to MSH-7) and subject; no clinicalStatus, category, encounter or identifier. c1's PRB Condition carries clinicalStatus active (PRB-14), verificationStatus confirmed, category problem-list-item, encounter, the visit-number identifier (PV1-19, system urn:id:CLINIC) and an extID identifier, onset and recordedDate from PRB-7.
3. Encounter carries subject; identifiers to be checked for the visit number (receiver encounter collapse keys on it).
4. Resource/_Condition.liquid has slots for encounter, identifier, onsetDateTime, verificationStatus and code; no clinicalStatus or category slot; the A04 root passes DG1 without an encounter.

Consequences, recorded for the H5 amendment:
- Author PPR_PC1 root template (tools/c2_templates/), modelled on ADT_A04's MSH/PID/PV1 blocks, with a PRB loop producing a Condition that mirrors c1's field for field (code PRB-3, onset and recordedDate PRB-7, clinicalStatus PRB-14, verificationStatus, category problem-list-item, encounter PV1-19, visit-number identifier, subject). Shipped partials are not edited; the shipped checksum stays b1abbd0fb1651482.
- Minimum receiver steps for c2 (R steps, to be specified from the clean stream and probes only, before the gate): unwrap the Status/FhirResource wrapper; drop MessageHeader and Provenance; link Observation and Condition to the Encounter of their own bundle; confirm the Encounter visit-number identifier for the collapse and rule 2's PV1-4.3 system.
- Gate before the tag: c2+ clean arm IPP/DEN/DENEX/NUM beside c1 for both measures, with "rule 3 applied to N Conditions" for both arms; c2-shipped run once as the structural row.
