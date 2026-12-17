# Clean-arm difference inventory: pkgs/v2asm/cm5/A (ref) against pkgs/v2asm/c2p/A (test)

Patients compared 22481; in ref but not test 0. Python 3.13.3. Definition: see scripts/c2_nonsubstantive_diff.py docstring.

## Substantive (measure-read projections)

| type | patients differing | resources differing |
|---|---|---|
| Condition | 58 | 198 |
| DiagnosticReport | 7 | 14 |
| Encounter | 87 | 196 |
| MedicationRequest | 0 | 0 |
| Observation | 7 | 34 |
| Patient | 0 | 0 |
| Procedure | 0 | 0 |
| ServiceRequest | 15844 | 77502 |

Projection elements that differ (resources counted on both sides, with the codes of the resources involved):

| type | element | codes | resources |
|---|---|---|---|
| Condition | abatement | 10939881000119105 | 2 |
| Condition | abatement | 1149222004 | 2 |
| Condition | abatement | 125605004 | 2 |
| Condition | abatement | 160903007 | 4 |
| Condition | abatement | 160904001 | 8 |
| Condition | abatement | 195662009 | 4 |
| Condition | abatement | 263102004 | 2 |
| Condition | abatement | 314529007 | 16 |
| Condition | abatement | 361055000 | 2 |
| Condition | abatement | 422650009 | 2 |
| Condition | abatement | 423315002 | 2 |
| Condition | abatement | 424393004 | 6 |
| Condition | abatement | 444814009 | 4 |
| Condition | abatement | 66383009 | 2 |
| Condition | abatement | 73438004 | 2 |
| Condition | abatement | 73595000 | 8 |
| Condition | onset | 10939881000119105 | 2 |
| Condition | onset | 124171000119105 | 2 |
| Condition | onset | 160903007 | 20 |
| Condition | onset | 160904001 | 6 |
| Condition | onset | 160968000 | 4 |
| Condition | onset | 161744009 | 2 |
| Condition | onset | 18718003 | 2 |
| Condition | onset | 195662009 | 2 |
| Condition | onset | 224295006 | 2 |
| Condition | onset | 224299000 | 6 |
| Condition | onset | 266948004 | 4 |
| Condition | onset | 267020005 | 2 |
| Condition | onset | 271737000 | 2 |
| Condition | onset | 314529007 | 24 |
| Condition | onset | 39898005 | 2 |
| Condition | onset | 399211009 | 2 |
| Condition | onset | 399261000 | 2 |
| Condition | onset | 40055000 | 4 |
| Condition | onset | 422650009 | 4 |
| Condition | onset | 423315002 | 2 |
| Condition | onset | 473461003 | 2 |
| Condition | onset | 64859006 | 4 |
| Condition | onset | 65363002 | 2 |
| Condition | onset | 66383009 | 8 |
| Condition | onset | 706893006 | 4 |
| Condition | onset | 714628002 | 4 |
| Condition | onset | 73595000 | 10 |
| Condition | onset | 741062008 | 2 |
| DiagnosticReport | dates | 4548-4 | 4 |
| DiagnosticReport | dates | 85354-9 | 10 |
| Encounter | period |  | 196 |
| Observation | effective | 4548-4 | 4 |
| Observation | effective | 8462-4 | 10 |
| Observation | effective | 8480-6 | 10 |
| Observation | effective | 85354-9 | 10 |
| ServiceRequest | dates | 4548-4 | 25692 |
| ServiceRequest | dates | 85354-9 | 51810 |
| ServiceRequest | intent | 4548-4 | 25692 |
| ServiceRequest | intent | 85354-9 | 51810 |
| ServiceRequest | status | 4548-4 | 25692 |
| ServiceRequest | status | 85354-9 | 51810 |

substantive total: 16003 patient-type pairs
- example 006a4e63-4416-abd6-9600-3d947d147bdb.json ServiceRequest: ref-only [('unknown', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (('occurrenceDateTime', '1791835541.0'),), (), 'order')] / test-only [('active', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (), (), 'filler-order')]
- example 006b0ccf-2f51-6d0c-0949-2765ec2185a1.json ServiceRequest: ref-only [('unknown', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (('occurrenceDateTime', '1773019932.0'),), (), 'order')] / test-only [('active', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (), (), 'filler-order')]
- example 00746cfd-e7ac-aa64-52d3-17922c0556f0.json ServiceRequest: ref-only [('unknown', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (('occurrenceDateTime', '1786922445.0'),), (), 'order')] / test-only [('active', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (), (), 'filler-order')]
- example 00752f7c-4132-b952-ffc3-f5b98bda6e9e.json ServiceRequest: ref-only [('unknown', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (('occurrenceDateTime', '1786574809.0'),), (), 'order')] / test-only [('active', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (), (), 'filler-order')]
- example 0077f599-8dc6-e792-832e-37b85b51ce54.json ServiceRequest: ref-only [('unknown', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (('occurrenceDateTime', '1775338506.0'),), (), 'order')] / test-only [('active', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (), (), 'filler-order')]
- example 00783ea1-f0d5-47a1-3430-dfd8741b3b00.json ServiceRequest: ref-only [('unknown', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (('occurrenceDateTime', '1785845820.0'),), (), 'order')] / test-only [('active', frozenset({('http://loinc.org', '85354-9')}), frozenset(), (), (), 'filler-order')]

## Non-substantive: resource counts

| type | ref | test | patients with a different count | read by a measure |
|---|---|---|---|---|
| Condition | 437540 | 437540 | 0 | yes |
| DiagnosticReport | 38751 | 38751 | 0 | yes |
| Encounter | 322955 | 322955 | 0 | yes |
| Location | 0 | 128175 | 18162 | no |
| MedicationRequest | 432221 | 432221 | 0 | yes |
| Observation | 90887 | 90887 | 0 | yes |
| Organization | 22481 | 36324 | 22481 | no |
| Patient | 22481 | 22481 | 0 | yes |
| Procedure | 1204170 | 1204170 | 0 | yes |
| ServiceRequest | 38751 | 38751 | 0 | yes |
| Specimen | 12846 | 51597 | 15844 | no |

Patients whose order of measure-read entries differs: 22481 (compared as multisets above, so order cannot change a projection)

## Non-substantive: JSON paths present in one arm only, or in a different number of resources

| path | ref resources | test resources |
|---|---|---|
| Condition.code.text | 437540 | 0 |
| Condition.identifier.system | 437540 | 385700 |
| Condition.identifier.type.coding.code | 437540 | 385700 |
| Condition.identifier.type.coding.display | 437540 | 0 |
| Condition.identifier.type.coding.system | 437540 | 385700 |
| Condition.identifier.type.text | 0 | 385700 |
| Condition.identifier.value | 437540 | 385700 |
| Condition.meta.extension.url | 437540 | 0 |
| Condition.meta.extension.valueCodeableConcept.coding.code | 437540 | 0 |
| Condition.meta.extension.valueCodeableConcept.coding.system | 437540 | 0 |
| Condition.meta.extension.valueDateTime | 437540 | 0 |
| Condition.meta.extension.valueString | 437540 | 0 |
| DiagnosticReport.code.text | 38751 | 0 |
| DiagnosticReport.encounter.reference | 38751 | 0 |
| DiagnosticReport.identifier.system | 38751 | 0 |
| DiagnosticReport.identifier.value | 38751 | 0 |
| DiagnosticReport.meta.extension.url | 38751 | 0 |
| DiagnosticReport.meta.extension.valueCodeableConcept.coding.code | 38751 | 0 |
| DiagnosticReport.meta.extension.valueCodeableConcept.coding.system | 38751 | 0 |
| DiagnosticReport.meta.extension.valueDateTime | 38751 | 0 |
| DiagnosticReport.meta.extension.valueString | 38751 | 0 |
| DiagnosticReport.specimen.reference | 12846 | 38751 |
| Encounter.identifier.type.coding.display | 322955 | 0 |
| Encounter.identifier.type.text | 0 | 322955 |
| Encounter.length.code | 322955 | 0 |
| Encounter.length.system | 322955 | 0 |
| Encounter.length.unit | 322955 | 0 |
| Encounter.length.value | 322955 | 0 |
| Encounter.location.location.reference | 0 | 322955 |
| Encounter.location.status | 0 | 322955 |
| Encounter.meta.extension.url | 322955 | 0 |
| Encounter.meta.extension.valueCodeableConcept.coding.code | 322955 | 0 |
| Encounter.meta.extension.valueCodeableConcept.coding.system | 322955 | 0 |
| Encounter.meta.extension.valueDateTime | 322955 | 0 |
| Encounter.meta.extension.valueString | 322955 | 0 |
| Encounter.reasonReference.reference | 32669 | 0 |
| Encounter.serviceProvider.reference | 322955 | 0 |
| Encounter.text.div | 0 | 322955 |
| Encounter.text.status | 0 | 322955 |
| Encounter.type.coding.display | 0 | 322955 |
| Location.description | 0 | 128175 |
| Location.id | 0 | 128175 |
| Location.mode | 0 | 128175 |
| Location.name | 0 | 128175 |
| Location.physicalType.coding.code | 0 | 128175 |
| Location.physicalType.coding.system | 0 | 128175 |
| Location.resourceType | 0 | 128175 |
| Observation.basedOn.reference | 0 | 64656 |
| Observation.code.text | 64982 | 326 |
| Observation.extension.url | 0 | 64656 |
| Observation.extension.valueCodeableConcept.coding.code | 0 | 64656 |
| Observation.extension.valueCodeableConcept.coding.display | 0 | 64656 |
| Observation.extension.valueCodeableConcept.coding.system | 0 | 64656 |
| Observation.extension.valueCodeableConcept.text | 0 | 64656 |
| Observation.identifier.system | 64656 | 0 |
| Observation.identifier.value | 64656 | 0 |
| Observation.meta.extension.url | 64656 | 0 |
| Observation.meta.extension.valueCodeableConcept.coding.code | 64656 | 0 |
| Observation.meta.extension.valueCodeableConcept.coding.system | 64656 | 0 |
| Observation.meta.extension.valueDateTime | 64656 | 0 |
| Observation.meta.extension.valueString | 64656 | 0 |
| Organization.id | 22481 | 36324 |
| Organization.identifier.system | 22481 | 36324 |
| Organization.identifier.value | 22481 | 36324 |
| Organization.meta.extension.url | 22481 | 0 |
| Organization.meta.extension.valueCodeableConcept.coding.code | 22481 | 0 |
| Organization.meta.extension.valueCodeableConcept.coding.system | 22481 | 0 |
| Organization.meta.extension.valueDateTime | 22481 | 0 |
| Organization.meta.extension.valueString | 22481 | 0 |
| Organization.name | 22481 | 0 |
| Organization.resourceType | 22481 | 36324 |
| Patient.meta.extension.url | 22481 | 0 |
| Patient.meta.extension.valueCodeableConcept.coding.code | 22481 | 0 |
| Patient.meta.extension.valueCodeableConcept.coding.system | 22481 | 0 |
| Patient.meta.extension.valueDateTime | 22481 | 0 |
| Patient.meta.extension.valueString | 22481 | 0 |
| Patient.name.text | 22481 | 0 |
| ServiceRequest.code.text | 38751 | 0 |
| ServiceRequest.identifier.system | 38751 | 0 |
| ServiceRequest.identifier.type.coding.code | 38751 | 0 |
| ServiceRequest.identifier.type.coding.display | 38751 | 0 |
| ServiceRequest.identifier.type.coding.system | 38751 | 0 |
| ServiceRequest.identifier.value | 38751 | 0 |
| ServiceRequest.meta.extension.url | 38751 | 0 |
| ServiceRequest.meta.extension.valueCodeableConcept.coding.code | 38751 | 0 |
| ServiceRequest.meta.extension.valueCodeableConcept.coding.system | 38751 | 0 |
| ServiceRequest.meta.extension.valueDateTime | 38751 | 0 |
| ServiceRequest.meta.extension.valueString | 38751 | 0 |
| ServiceRequest.occurrenceDateTime | 38751 | 0 |
| ServiceRequest.specimen.reference | 0 | 38751 |
| Specimen.collection.collectedDateTime | 12846 | 51597 |
| Specimen.id | 12846 | 51597 |
| Specimen.identifier.type.coding.code | 0 | 12846 |
| Specimen.identifier.type.coding.system | 0 | 12846 |
| Specimen.meta.extension.url | 12846 | 0 |
| Specimen.meta.extension.valueCodeableConcept.coding.code | 12846 | 0 |
| Specimen.meta.extension.valueCodeableConcept.coding.system | 12846 | 0 |
| Specimen.meta.extension.valueDateTime | 12846 | 0 |
| Specimen.meta.extension.valueString | 12846 | 0 |
| Specimen.resourceType | 12846 | 51597 |
| Specimen.type.text | 12846 | 0 |

## Trace of the date rows (scripts/c2_dst_pairs.py, evidence/c2_dst_pairs_2026-12-17.txt)
Every differing date pairs with one of the same wall-clock time; unpaired 0.
All pairs are 01:00-01:59 local on a fall-back Sunday: first converter -04:00, c2+ -05:00.
Named convention (repeated hour); no population effect on the clean arm (gate identical, 22,481 patients).
