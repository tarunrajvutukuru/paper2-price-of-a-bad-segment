# Validator error kinds by origin

raw (per-message converter output): 2453 errors, 21 kinds; assembled: 2253 errors, 30 kinds

| origin | count in raw | count in assembled | error kind (ids masked) |
|---|---|---|---|
| converter | 304 | 205 | The extension http://ibm.com/fhir/cdm/StructureDefinition/source-data-model-version could not be found so is not allowed here |
| converter | 304 | 205 | The extension http://ibm.com/fhir/cdm/StructureDefinition/process-timestamp could not be found so is not allowed here |
| converter | 304 | 205 | The extension http://ibm.com/fhir/cdm/StructureDefinition/source-record-id could not be found so is not allowed here |
| converter | 304 | 205 | The extension http://ibm.com/fhir/cdm/StructureDefinition/process-client-id could not be found so is not allowed here |
| converter | 304 | 205 | The extension http://ibm.com/fhir/cdm/StructureDefinition/source-event-trigger could not be found so is not allowed here |
| converter | 304 | 205 | The extension http://ibm.com/fhir/cdm/StructureDefinition/source-record-type could not be found so is not allowed here |
| converter | 304 | 205 | The extension http://ibm.com/fhir/cdm/StructureDefinition/source-event-timestamp could not be found so is not allowed here |
| assembly or side channel | 0 | 195 | The reference 'Location?identifier=https://github.com/synthetichealth/synthea/ID' is a conditional reference, and conditional references are |
| assembly or side channel | 0 | 195 | Relative URLs must be of the format [ResourceName]/[id]. Encountered Location?identifier=https://github.com/synthetichealth/synthea/ID |
| converter | 75 | 75 | The fullUrl must be an absolute URL (not 'Organization/clinic') |
| converter | 67 | 67 | The fullUrl must be an absolute URL (not 'Condition/ID') |
| assembly or side channel | 0 | 66 | Unable to find a profile match for Encounter/ID among choices: http://hl7.org/fhir/us/qicore/StructureDefinition/qicore-encounter |
| assembly or side channel | 0 | 46 | Unable to find a profile match for Organization/clinic among choices: http://hl7.org/fhir/us/qicore/StructureDefinition/qicore-organization |
| converter | 75 | 46 | The fullUrl must be an absolute URL (not 'Encounter/ID') |
| assembly or side channel | 0 | 46 | Multiple matches in bundle for reference Organization/clinic |
| assembly or side channel | 0 | 32 | Constraint failed: us-core-21: 'requester SHALL be present if intent is "order"' |
| assembly or side channel | 0 | 6 | Observation.category: minimum required = 1, but only found 0 (from http://hl7.org/fhir/us/qicore/StructureDefinition/qicore-simple-observati |
| converter | 6 | 6 | The fullUrl must be an absolute URL (not 'Observation/ID') |
| assembly or side channel | 0 | 5 | Constraint failed: bdl-7: 'FullUrl must be unique in a bundle, or else entries with the same fullUrl must have different meta.versionId (exc |
| assembly or side channel | 0 | 5 | UUIDs must be valid and lowercase (ID) |
| converter | 3 | 3 | Slice 'Observation.component:SystolicBP': a matching slice is required, but not found (from http://hl7.org/fhir/StructureDefinition/bp/4.0.1 |
| converter | 3 | 3 | Observation.component: minimum required = 2, but only found 0 (from http://hl7.org/fhir/StructureDefinition/bp/4.0.1) |
| converter | 3 | 3 | The fullUrl must be an absolute URL (not 'DiagnosticReport/ID') |
| converter | 3 | 3 | The fullUrl must be an absolute URL (not 'ServiceRequest/ID') |
| converter | 3 | 3 | This element does not match any known slice defined in the profile http://hl7.org/fhir/StructureDefinition/bp/4.0.1 and slicing is CLOSED: B |
| converter | 3 | 3 | Slice 'Observation.category:VSCat': a matching slice is required, but not found (from http://hl7.org/fhir/StructureDefinition/bp/4.0.1). Not |
| converter | 3 | 3 | Slice 'Observation.component:DiastolicBP': a matching slice is required, but not found (from http://hl7.org/fhir/StructureDefinition/bp/4.0. |
| converter | 3 | 3 | BPCode: magic LOINC code 85354-9 required, but not found (from http://hl7.org/fhir/StructureDefinition/bp/4.0.1). Note that other Observatio |
| converter | 3 | 3 | Observation.category: minimum required = 1, but only found 0 (from http://hl7.org/fhir/StructureDefinition/bp/4.0.1) |
| assembly or side channel | 0 | 1 | Unable to find a profile match for Condition/ID among choices: http://hl7.org/fhir/us/qicore/StructureDefinition/qicore-condition-encounter- |
| converter | 75 | 0 | The fullUrl must be an absolute URL (not 'Patient/ID') |
