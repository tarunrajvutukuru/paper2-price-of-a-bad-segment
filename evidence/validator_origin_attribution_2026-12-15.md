# Validator error kinds on the clean arm: origin attribution, 2026-12-15 (closes the H4 origin question, reviewer condition (f))

Sample: five patients (first five folders of the clean arm), assembled bundles from cm3, cm4 and cm5, raw per-message converter output of the
same patients; validator 7.0.10, QI-Core 6.0.0 loaded, terminology server off. Tests in order:
1. Raw vs assembled (evidence/validator_error_origins_2026-12-14.md): 20 kinds present in the raw converter output (converter-origin);
   10 kinds appearing only after assembly.
2. Receiver changes (cm4, cm5): side channel drops Location references and keeps requester as display text; stage 0 keeps one Organization
   per identifier; stage 4c tags the general observation profile only with a category. Assembly-only kinds 10 -> 7 -> 4; scoring identical
   at each step (22,481/22,481 both measures), inversion PASS each time.
3. Converter extensions removed, nothing else (scripts/strip_converter_extensions.py): errors per bundle 106/256/442/169/241 ->
   24/73/107/38/54; the Condition profile-match kind vanished (derived from the extensions); Encounter and Organization kinds stayed.
4. FullUrls made absolute in addition: Encounter and Organization kinds stayed (not the fullUrl form).
5. Single resources validated alone against their QI-Core profile (BLOCK 149): Encounter: 0 errors; Organization: 1 error,
   Organization.active minimum 1 (the converter emits no active).

Attribution of every kind on the clean arm:
| kind | origin | handling |
|---|---|---|
| unknown ibm.com/fhir/cdm meta extensions (7 kinds, every resource) | converter form | the finding ("invalid but right") |
| fullUrl not a valid UUID; relative fullUrls (Condition, Encounter, Observation, Organization, DiagnosticReport, ServiceRequest) | converter form | the finding |
| Observation vital-sign rule (bp|4.0.1 category, components, BPCode on the converter's component Observations) | converter content (one Observation per OBX, no category) | the finding |
| Organization profile match (Organization.active absent) | converter content | the finding |
| Condition profile match | derived from the extensions | counted with the extensions |
| Encounter profile match on references (66) | validator reference-target handling in collection bundles (the resource passes alone) | reported as validator behaviour; cancels in the differential |
| Patient fullUrl urn:uuid around the converter's id (5) | receiver | apparatus, stated |
| Location conditional references; us-core-21 on orders; duplicate Organization entries; category-less component Observations tagged | receiver (before 2026-12-15) | changed before the tag; absent from cm5 |
Consequence for H4: the differential comparison per patient cancels every kind above; a defect is "caught" only by an error it adds.
