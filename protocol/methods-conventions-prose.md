# Receiver conventions (Methods subsection, prose draft 2026-12-15, for the author's approval; content as in methods-conventions.md)

## The receiver

The clean arm carries each synthetic record through HL7 v2 messages, the pinned converter (LinuxForHealth hl7v2-fhir-converter 1.0.19)
and a receiver of my own that prepares the converter's output for the measure engine. Its conventions were set before the first defect run
and are the same in every arm. Each one is deterministic and counted, and each one represents information the message
already carries in the form the engine reads; none writes a clinical fact the message does not state. The three normalization rules and the
profile tags are invertible: a script removes them and recovers the stage 0 bundle exactly, for all 22,481 patients. The arms that omit a
convention are reported as structural rows (arm B, rule-2-only, SPM-absent and native chronic-diagnosis). The counts below are from the
clean arm cm5 (22,481 records, 513,875 messages).

**Identity.** The converter yields one Patient resource per message, carrying the PID-3 identifier, and an ADT A40 yields a Patient whose
MRG-1 identifier is marked old with a "replaces" link to the surviving identity. The receiver keeps every delivered Patient, groups them by
identifier equality and by those links, and writes one bundle per group under its primary identifier. I did not let the receiver reach past
the message to the source record for identity, because the identity defects (a missing birth date, a wrongful merge, an unmerged duplicate)
act on exactly this step, and a receiver that consulted the source would undo what the defect is meant to show. In the clean arm the 513,875
delivered Patients resolve to 22,481 identity groups with none dropped and none retired; four pre-written proof cases, each matched,
establish the rule.

**One Encounter per visit, one Organization per sender.** Every message with a PV1 segment yields an Encounter, so a visit that is sent in
several messages (admission, update, result, problem) appears several times, each carrying the visit number from PV1-19. The receiver keeps
the first Encounter for a visit number in arrival order and collapses the later ones onto it, redirecting references. A feed that re-sends a
visit does not create a new visit, and the measures count encounters and read their periods. Under a defect that alters a single message
of a visit, as the receiver-zone class does, the collapsed Encounter therefore carries whichever message arrived first, and the effect on
that encounter depends on which of the visit's messages was sampled. Organizations arrive the same way, one per message and identical apart
from per-message metadata; the first per identifier is kept. In the clean arm, 513,875
Encounters were delivered, 190,920 were collapsed and 322,955 kept; kept and collapsed Encounters agreed on period and type in every case.
Organizations: 513,875 delivered, 491,394 collapsed, 22,481 kept.

**Rule 1, the blood-pressure panel.** The converter maps each OBX segment to one Observation, so a systolic and a diastolic value arrive as
two results. The US Core blood-pressure profile that the measure logic reads is a panel (LOINC 85354-9) with the two values as components.
When a message carries both values, the receiver retains both Observations and adds a panel Observation whose hasMember references them,
with the values as components. Without the panel the engine finds no blood-pressure reading at all and the patient fails the measure
(verification case C15: split blood-pressure Observations score 0). Retaining the components keeps the step invertible by deletion. The clean arm has 25,905 panels and
no unpaired result; the panels equal the source values except in the repeated fall-back hour, where an offset-less message cannot say which
occurrence it means.

**Rule 2, the encounter type's code system.** The message carries the visit type as a code and a coding-system name in PV1-4, components 1
and 3. The converter maps the code to Encounter.type and discards the coding-system name, whatever it is (verified at commit 4e104e5).
From the delivered PV1-4.3 of the message that carried the visit, the receiver reads the name back from the delivered PV1-4.3 of the message that carried the visit, keyed by visit number, and writes
it as the code system, mapping the name to its URL the way the converter maps the same names in other fields. Nothing is read from outside
the message. Encounters are matched on system and code by both measures, and a code without a system matches nothing. All 322,955 kept
Encounters carry the restored system. It is a receiver policy, and I report it as one; the arm without it is a structural row.

**Rule 3, the encounter-diagnosis category.** The FHIR R4 mapping from v2 gives a Condition built from a PRB segment the category
problem-list-item and a Condition built from a DG1 segment the category encounter-diagnosis, and the converter follows it. CMS165 reads the
union of the two categories (CQL lines 42 to 44); CMS122 reads encounter-diagnosis alone (line 55). When a problem-list Condition is
delivered together with the visit's PV1, so that Condition.encounter is set from it, and carries a clinical status from PRB-14, the receiver
adds the encounter-diagnosis category beside problem-list-item. The condition was delivered in the context of the visit and with a delivered
status, and the receiver records that context as the category the FHIR definition reserves for conditions in the context of an encounter.
Nothing is added when either condition fails; the narrow form keeps the category tied to a delivered encounter and a delivered status rather
than to an assumption. Without this rule the diabetes measure sees no diabetic patient through the problem route. The rule was applied
385,700 times in the clean arm.

**Profile tags.** The engine (fqm-execution 1.8.6, profile trust on) selects resources by the QI-Core 6.0.0 or US Core profile declared in
meta.profile, and the converter declares none. The receiver assigns profiles from a set table by resource type and content: Patient,
Encounter, Procedure, MedicationRequest, Coverage, ServiceRequest, Device and DeviceRequest by type; Condition by its categories;
Observation by code and category (the US Core vital-sign profiles for the vital-sign codes, the laboratory profile when the laboratory
category is present, the screening-assessment profile for surveys, and the general QI-Core observation profile only when a category is
present). The content read is the resource's own code and category as delivered, nothing from the source. An untagged resource is invisible
to the engine, so a resource whose content does not meet the table's condition is left untagged rather than tagged wrongly; the converter's
component blood-pressure Observations carry no category and stay untagged, and the measure reads the panel. I withdrew the alternative,
content-based classification with profile trust off, after it counted every Observation as a blood-pressure reading on realistic records.
Tag counts by type and profile are in the evidence file.

**The side channel for exclusion-bearing resources.** The converter's Procedure template carries no code and no date and writes the status
"unknown", and the message types the clean arm sends do not carry medication orders or the other content the exclusion logic reads. Rather
than write a status the message does not state, the receiver takes Procedure, MedicationRequest, ServiceRequest, DeviceRequest, Coverage and
the Observations the exclusion logic reads directly (the four direct-reference codes 45755-6, 98181-1, 71802-3 and 71007-9, and the Frailty
Symptom value set) from the source record through a declared channel, joined on the identifiers the messages delivered. References to
encounters the messages did not deliver are dropped. That cannot touch a population, by construction: the only encounter reference either
measure reads is on the blood-pressure Observation (CMS165 CQL, BloodPressure.encounter.getEncounter().class, the one such read in both
measures), which travels the message route with its PV1 and is never a side-channel resource; gate 1 confirms it, with exclusions identical
to the direct scoring. The channel is declared so that a reader can see exactly what the v2 route did not carry, and the identity defects
still reach it through the join. In the clean arm the side channel added 1,636,717 resources (1,204,170 Procedure, 432,221 MedicationRequest, 326
Observation; ServiceRequest, DeviceRequest and Coverage contributed none in this population), dropped 651,007 encounter references, and
found a source for every patient.

**What the clean messages carry.** Each defect class is defined against the clean stream, so I state its properties: every timestamp
carries the precision the source has, with no date-only onsets; every encounter overlapping the measurement year is sent; laboratory results
carry SPM-4, without which the converter writes no laboratory category; each problem message carries the PV1 of the visit the source
recorded it in; MSH-9.3 carries the standard structure name; coding-system names are the ones the converter maps (LN, SCT, CPTM,
v3-rxNorm); and no timestamp carries an offset, the receiver zone being America/New_York, which is the convention the receiver-zone class
is defined against.

**Order and inversion.** Stage 0 (identity and the two collapses) runs first, then rules 1 to 3, then the profile tags, then the side
channel. Inversion removes the side channel, the tags and the three rules in that order and compares the result with the stage 0 bundle; the
comparison was exact for 22,481 of 22,481 patients, and I repeated it after each receiver change. The collapses in stage 0 are counted and
checked rather than inverted.
