# Receiver conventions (Methods draft, 2026-12-14; author edits into his own voice before the OSF text)

Scope. The clean arm carries the source record through HL7 v2 messages, the pinned converter (LinuxForHealth hl7v2-fhir-converter 1.0.19)
and a receiver that applies the conventions below, in this order, to every patient. Every convention is deterministic, applied identically
to the clean and defective arms, counted, and (for the rules and tags) invertible: scripts/invert_normalization.py restores the stage 0
bundle exactly. Stage 0 itself (identity grouping and the two collapses) is not inverted but counted. None infers a
clinical fact; each represents, in the form the measure engine reads, information the message already carries. Counts are from the clean arm
(cm5: 22,481 records, 513,875 messages, results/raw/assemble_cm5_A.jsonl) unless stated. The conventions were fixed before the first
defect run and are the same in every arm; the arms that omit a convention are reported as structural rows (arm B, rule-2-only, SPM-absent,
native chronic-diagnosis).

## 0. Identity (join rule, stage 0)
What the standard and converter do: each message yields its own Patient resource carrying the PID-3 identifier; an ADT A40 yields a Patient
whose MRG-1 identifier has use "old" and a link of type "replaces" to the surviving identity.
What the receiver does instead: every delivered Patient is kept; identities are grouped by identifier equality and by "replaces" links; each
group becomes one patient bundle named by its primary (non-old) identifier; the side channel (section 6) joins on delivered identifier values
only, never on the source record.
Why: the identity classes (missing birth date, wrongful merge, unmerged duplicate) act on exactly this step, and a receiver that reached past
the message to the source would undo the defect it is meant to show.
Count: 513,875 delivered Patient resources resolved to 22,481 identity groups; 0 Patients dropped, 0 retired (clean arm). Proofs: four
written cases, evidence/join_rule_proofs_2026-12-12.md.

## 1. One Encounter per visit, one Organization per sender
What the converter does: every message with a PV1 yields an Encounter, so a visit sent in several messages (admit, update, result, problem)
appears several times, each carrying the visit number (PV1-19) as Encounter.identifier.
What the receiver does instead: the first Encounter for a visit number in arrival order is kept; later Encounters with the same visit
number are collapsed onto it, and references to them are redirected.
Why: the measures count encounters and read their periods; a feed that re-sends a visit does not create a new visit. Consequence under a
defect that alters one message of a visit (the receiver-zone class, where sampled messages convert under the other zone): the collapsed
Encounter carries whichever message arrived first, so the class's effect on an encounter depends on which of the visit's messages was sampled.
The converter likewise yields one Organization (the sending facility) per message, identical apart from its per-message meta; the receiver
keeps the first per identifier.
Count: 513,875 Encounters delivered, 190,920 collapsed, 322,955 kept. Kept and collapsed Encounters agree on period and type for every
collapse (acceptance checklist item 7, 0 disagreements). Organizations: 513,875 delivered, 491,394 collapsed, 22,481 kept (one per patient bundle).

## 2. Blood-pressure panel (rule 1)
What the standard and converter do: the converter maps each OBX to one Observation (systolic and diastolic as two results); the US Core
blood-pressure profile that the measure logic reads is a panel (LOINC 85354-9) with the two values as components.
What the receiver does instead: when a message carries systolic and diastolic results, the receiver retains both Observations and adds a
panel Observation whose hasMember references them, with the two values as components; the panel's id is derived from the two member ids.
Why: without a panel the engine finds no blood-pressure reading and the patient fails the measure (verification case C15: split BP
Observations score 0; arm B is the encounter-type arm, not this). Retaining the components keeps the step invertible by deletion.
Count: 25,905 panels, 0 unpaired results. Panels string-equal to the source values except in the repeated fall-back hour (item 6).

## 3. Encounter type code system (rule 2)
What the converter does: the message carries the visit type as code and coding-system name in PV1-4 (components 1 and 3); the converter
maps the code to Encounter.type and discards the coding-system name, whatever it is (verified at the pinned commit).
What the receiver does instead: the receiver reads the coding-system name back from the delivered PV1-4.3 of the message that carried the
visit (keyed by visit number) and writes it as the code system, mapping the name to its URL exactly as the converter maps the same names in
other fields. Nothing is read from outside the message.
Why: the measures' encounter value sets are matched on system and code; a code without a system matches nothing. The message had the
information; the converter dropped it; the receiver restores it from the delivered field.
Count: 322,955 Encounters (every kept Encounter). This is a receiver policy, stated as such; the arm without it is a structural row.

## 4. Encounter-diagnosis category for problems delivered in a visit (rule 3)
What the standard does: the FHIR R4 v2 mapping gives a Condition from PRB the category problem-list-item and a Condition from DG1 the
category encounter-diagnosis; the converter follows it. CMS165 reads the union of both categories (CQL lines 42 to 44); CMS122 reads
encounter-diagnosis alone (line 55).
What the receiver does instead: when a problem-list Condition is delivered with the visit's PV1 (Condition.encounter set from it) and
carries a clinical status from PRB-14, the receiver adds the encounter-diagnosis category beside problem-list-item. Nothing is added when
either condition fails.
Why: the condition was delivered in the context of the visit and with a delivered status; the receiver records that context as the
encounter-diagnosis category, which the FHIR category definition reserves for conditions in the context of an encounter. The narrow form
keeps the category tied to a delivered encounter and a delivered status rather than to an assumption. Without it the diabetes measure sees
no diabetic patient through the problem route (PROTOCOL.md, stage 4b rule 3).
Count: 385,700 applications (rule3_applied).

## 5. Profile tags (stage 4c)
What the standard and engine do: the measure engine (fqm-execution 1.8.6, profile trust on) selects resources by the QI-Core 6.0.0 or US Core
profile declared in meta.profile; the converter declares none.
What the receiver does instead: a fixed content table assigns profiles by resource type and content (Patient, Encounter, Procedure,
MedicationRequest, Coverage, ServiceRequest, Device, DeviceRequest by type; Condition by its categories; Observation by code and category:
the US Core vital-sign profiles for the vital codes, the lab profile when the laboratory category is present, the screening-assessment
profile for surveys; the general QI-Core observation profile only when a category is present). The content read is the resource's own
code and category as delivered, nothing from the source. An untagged resource is invisible to the engine, so a resource whose content does
not meet the table's condition gets no tag rather than a wrong one: the converter's component blood-pressure Observations carry no category
and are left untagged (the measure reads the panel).
Why: the engine's alternative, classifying by content with profile trust off, counted every Observation as a blood-pressure reading on
realistic records (withdrawn 2026-12-07).
Count: scripts/count_profile_tags.py over the clean arm (evidence/profile_tag_counts_2026-12-14.txt).

## 6. Exclusion-bearing resources through a declared side channel (stage 4d, option D)
What the converter does: its Procedure template carries no code and no date and writes status "unknown"; medication orders and the other
exclusion-bearing content are not carried by the message types the clean arm sends.
What the receiver does instead: Procedure, MedicationRequest, ServiceRequest, DeviceRequest, Coverage, and the Observations the exclusion
logic reads directly (the four direct-reference codes 45755-6, 98181-1, 71802-3 and 71007-9, and the Frailty Symptom value set) are taken
from the source record through a declared channel, joined on the identifiers the messages delivered (section 0); references to encounters
the messages did not deliver are dropped. No status is written that the source does not state. Dropping those references cannot touch a
population, by construction: the only encounter reference either measure's logic reads is on the blood-pressure Observation
(CMS165 CQL: BloodPressure.encounter.getEncounter().class, the one .encounter read in both measures), which travels the message route with
its PV1 and is never a side-channel resource; gate 1 confirms it (exclusions identical to the direct scoring).
Why: writing "completed" on a converter Procedure would state a fact the message does not carry; the alternative, dropping the exclusions,
is a structural row (rule-2-only arm: 121 exclusions lost). The channel is declared so that readers can see exactly what the v2 route did not
carry, and the identity classes still reach it through the join.
Count: 1,636,717 resources (Procedure 1,204,170; MedicationRequest 432,221; Observation 326; ServiceRequest, DeviceRequest and Coverage
none in this population); 651,007 encounter references dropped; 0 patients without a source.

## 7. Clean-arm generation conventions (what the messages carry)
Each is a property of the clean stream, not a receiver step, and is stated because a defect class is defined against it: every timestamp
carries the precision the source has (seconds; no date-only onsets); every encounter overlapping the measurement year is sent; laboratory
results carry SPM-4 (the converter writes the laboratory category only with it); each problem message carries the PV1 of the visit the source
recorded it in; MSH-9.3 carries the standard structure name; code-system names are the ones the converter maps (LN, SCT, CPTM, v3-rxNorm);
no timestamp carries an offset, and the receiver zone is America/New_York (the convention the receiver-zone class is defined against:
sampled messages are converted under a different zone).

## 8. Second converter arm c2+: R steps (representation steps before stage 0)
The second converter (microsoft/FHIR-Converter, pinned; arm c2+ = shipped templates plus the pinned author PPR_PC1 template) writes some
delivered facts in forms the unchanged receiver does not read. Each R step re-expresses one such fact; none adds a fact the message does not
carry. Rule (PROTOCOL.md, second converter arm): representation, never a fact; a deterministic function of a named field of the delivered
message; counted; identical in every c2+ arm. Designed against the clean stream and the probes only (scripts/c2_r_steps.py). R steps act on
the converter output before stage 0; the inversion check (stage 0 onwards) is exact for 22,481 of 22,481 patients on c2+ as on c1.

| step | what it does | message field read | count, full clean stream (2026-12-17) |
|---|---|---|---|
| R1 | unwrap the CLI output; drop MessageHeader, Provenance and the batch 'request' field | none (plumbing) | 513,875 messages; 513,875 MessageHeader and 217,599 Provenance dropped |
| R2 | Observation.encounter from the bundle's Encounter when absent | PV1 | 64,656 |
| R3 | a Condition referenced from Encounter.diagnosis (DG1) gets encounter and category encounter-diagnosis when absent (the base specification's DG1 default, which the first converter writes) | DG1, PV1 | 51,840 |
| R4 | Encounter.type placeholder system (http://example.com/v2-to-fhir-converter/CodeSystem/...) removed, so rule 2 restores PV1-4.3 as for the first converter | PV1-4.3 (through rule 2) | 513,875 |
| R5 | messages with no root template recorded (.error.txt) | MSH-9 | 0 on c2+ (385,700 PPR on c2-shipped) |
| R6 | Encounter.status in-progress set to finished when PV1-45 is present, as the first converter writes it | PV1-45 | 89,424 |
| R7 | an ORU^R01 Observation with no category gets category laboratory when SPM-4 is present, as the first converter's Observation mapping does | SPM-4 | 12,846 given; 51,810 without SPM-4 left uncategorised in both arms |

The R-step set is itself an H5 result: the conventions the second converter forces on a receiver (PROTOCOL.md, second converter arm).

Apparatus observation for Methods (not a result, not priced; reviewer instruction 2026-12-17): an omission in the author-written template, found by the clean-arm gate and corrected before the tag. In c2+ run 1 the template did not map PRB-9 (resolution date) to abatementDateTime; CMS165 initial population and denominator were untouched, while denominator exclusions fell from 245 to 213 (32 pregnancy exclusions not carried) and the numerator rose by 12 (the 12 of those 32 patients whose blood pressure was controlled). Exclusions are the fragile component: the rule-2-only structural row loses 121 exclusions the same way (evidence/structural_arms_2026-12-13.md). Evidence: evidence/c2_clean_gates_2026-12-16.md; template history in the pins (v1 superseded, v2 superseded, v3 pinned).

## 9. Scoring convention: patients with no record
A patient whose assembled bundle is empty (no Patient resource, because none of the patient's messages produced output) is counted as
"no record" and placed in no population (scripts/score_batches.py; decisions-log 2026-12-16). This decides what an initial population of
0 means under c2-shipped (4,319 of 22,481 patients with no record) and applies unchanged to every arm; on c1 and c2+ the count is 0.

## 10. Conventions that differ between the converters without moving a population (clean arm, 2026-12-17)
A difference is substantive if it changes a measure-read projection of a resource (scripts/c2_nonsubstantive_diff.py, definition fixed
before the full run); every other difference is listed by JSON path (evidence/c2_inventory_clean_2026-12-17.md). Two substantive
conventions remain, both named and neither moving a population on the clean arm (gate identical for 22,481 patients):
(a) ServiceRequest from OBR: status unknown, intent order and occurrenceDateTime (first converter) against status active, intent
filler-order and no occurrence date (second); 38,751 requests per arm (one per ORU OBR; the inventory counts 77,502 differing resources across both sides), all with codes no measure selects on ServiceRequest.
(b) The repeated fall-back hour: an offset-less local time in 01:00 to 01:59 on a daylight-saving end date is resolved to the earlier
offset (-04:00) by the first converter and the later (-05:00) by the second; 255 value pairs in 101 patients, each one hour apart
(evidence/c2_dst_pairs_2026-12-17.txt). Both are reported with the R-step set as converter conventions under H5.

## Order of application and inversion
Stage 0 (identity, visit and Organization collapse), then rules 1 to 3 (sections 2 to 4), 4c (tags), 4d (side channel). Inversion removes
4d, then the tags, then the three rules, and compares with the stage 0 bundle: exact for 22,481 of 22,481 patients (acceptance checklist
item 4; re-proven on cm4 and cm5, 2026-12-15). Stage 0's collapses are counted (section 1) and checked (item 7), not inverted.
