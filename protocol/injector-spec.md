# Defect injector specification (stage 5; written 2026-12-13 before any injector code; part of the tagged tree)

Scope. The injector edits the clean arm A message stream (pkgs/v2/<label>/A) and nothing else. Five core classes from Proposal v1.8 section 5,
the duplicate class in its two named forms (2026-12-12). Everything below is one rule; the independent reviewer's additions of 2026-12-13 are
folded in. Severities 1%, 5%, 20% (item 4.1). Seeds: core 2, 3, 4; apparatus 1 and 99; holdout 11 and 12 (protocol/seeds.md).

## 1. Classes, injection unit, exact edit (one form each)
| class | unit | eligible units | exact edit | sub-form |
|---|---|---|---|---|
| Null value | message (ORU) | ORU messages whose OBX carries a measure-read result (85354-9 components; 4548-4) dated in the measurement year | OBX-5 emptied on every OBX of the message; OBX-11 unchanged; nothing else | none ("truncated" is not a sub-form; if ever wanted it is its own class) |
| Code-system swap | message (ORU) | as above | OBX-3.3 and OBR-4.3 "LN" replaced by the fixed name "LNC" (probed 2026-12-13: becomes urn:id:LNC) | none; target name fixed, never sampled |
| Timezone shift | message (ORU, ADT, PPR) | messages with OBX-14, PV1-44/45 or EVN-2 in the measurement year | (a) one fixed wrong explicit offset "-0800" appended to those DTM fields; (b) no edit to the message; the sampled messages are converted with the receiver zone America/Los_Angeles (the converter's zone argument), every other message with the correct zone America/New_York, so the class is graded like the others (severity = % of eligible messages) | (b) primary, (a) secondary; each its own run row |
| Missing date of birth | patient (every message of the sampled patient) | patients with at least one message in the measurement year | PID-7 emptied in every message of the patient | none |
| Wrongful merge | patient pair | random pairs from the sampled patients, same facility (all one CLINIC here) | one ADT^A40 (PID-3 = survivor, MRG-1 = absorbed) placed after both patients' first message in stream order | identity form (a) |
| Unmerged duplicate | patient | as missing DOB | every message of the sampled patient after a random cut date (uniform over the patient's in-year message dates) carries a new MRN (<MRN>-2 in PID-3); no A40 | identity form (b) |

Severity = percentage of eligible units (messages for OBX classes and timezone; patients for the PID classes), never of all messages. Each run
reports units injected and patient-level exposure (section 6).

## 2. Manifest and inversion (checklist item 2 in a form that proves itself)
Every edit is written to a manifest row (message id, segment, field, before, after, class, seed). The clean stream must be re-derivable from the
defective stream plus the manifest, byte-identical; the acceptance check runs that inversion on every run. The no-change control is severity 0
through the same code path: output stream byte-identical to the input, manifest empty.

## 3. Blindness
The injector reads only the message stream and the seed. It never reads the measure packages, the value sets, the direct results, the assembled
bundles or the Synthea source. The acceptance checklist greps the injector's imports and file opens against an allow-list (the message directory,
the manifest path, the standard library).

## 4. Negative control
One run per measure at 20% severity on a field the converter maps and no measure reads: PID-5 (patient name) replaced by a fixed placeholder, per patient. (PID-11, address, was the first choice; the generated stream carries no address, so there is no field to edit; changed 2026-12-13 when the inversion check showed the edit was empty.) Expected delta zero on every component.
Reported beside the grid as the answer to "the pipeline moves on any edit".

## 5. Co-occurrence (H6, exploratory)
Pair: code-system swap (CS) and wrongful merge (MRG) at 20%, seed 2, one stream scored on both measures (amended 2026-12-15, before the tag;
the pair registered in Proposal v1.7 and here until 2026-12-15 was code-system swap and missing DOB, superseded for the reason below).
Independent draws for the two classes: sampling frames are the clean stream for both classes; application order (CS first, MRG last,
scripts/inject_cooccurrence.py) is for inversion only. Overlaps allowed and counted; not disjoint. Reason for the pair: H6 asks whether two
defects add or interact, so the pair must carry a mechanism for interaction. With missing DOB a patient is removed whole, numerator and
denominator together, and a swap on that patient is simply wasted: the only departure from additivity is the overlap term, which is
arithmetic. With a wrongful merge the partner's readings move into the survivor and the measure picks the most recent reading across both
histories, so a swap on the partner's reading can change which reading the survivor's measure sees: an identity defect alters what a content
defect can reach, the departure is confined to merged pairs, and its size is bounded by the merge fraction. The 2026-12-10 reasoning for
CS plus DOB (numerator and denominator losses compounding in a rate) was wrong once the gate rows showed missing DOB to be rate-neutral.
Prediction (exploratory, outside H1): per component, the single-class sign where one class acts; where both act, the net sign is not
predicted; the component deltas equal the sum of the two single-class cells to within the overlap for unmerged patients (about the product of
the severities, 4% of either effect at 20% and 20%); any departure beyond that is confined to merged pairs and reported as the interaction.

## 6. Exposure (defined here, not in the analysis script)
Patient-level exposure = denominator patients with at least one injected unit that reaches measure logic. "Reaches" per class, from the manifest
and the assembled bundle: null value and code-system swap: the edited OBX is the patient's most recent in-period reading of that code; timezone:
the edited field is on an in-period reading or encounter whose UTC date changes; missing DOB and the identity forms: the patient is scored (its
delivered identity group enters the engine). Exposure counts are reported beside every delta.

## 7. Subset reconversion (run-plan condition, 2026-12-13)
Only identity groups touched by at least one defective message are reconverted and reassembled; the reconverted subset is the closure of every
identity group any defective message touches (for a merge: both patients; for a split: the original MRN and the fragment). Before the first grid
run, one check per class: subset reconversion equals full reconversion, patient-identical, on one seed. The IPP-subset shortcut applies only to
the OBX-field classes (null value, code-system swap); timezone and the PID classes run on the full population.

## 8. Run rows (registry Block A)
ID = class-severity-measure-seed (NV-05-165-s1). Classes: NV null value, CS code-system swap, TZb timezone (receiver zone), DOB missing date of
birth, MRG wrongful merge, SPL unmerged duplicate. Core: 6 classes x 3 severities x 2 measures x 3 seeds (2, 3, 4) = 108 rows (the proposal's 150 counted
merge and split as one class with five seeds; the two forms were separated 2026-12-12; seeds fixed at three by the author on 2026-12-14, protocol/seeds.md). Secondary: TZa (wrong explicit offset) 2 rows at 20%, seed 1, one per
measure. Negative control 2 rows. Co-occurrence 2 rows at 20%, seed 1. Total before holdout: 114. Holdout: the 6 classes x 3 severities x 2
measures x seeds 11 and 12 on the holdout population = 72 rows. Machine budget is rebuilt from these counts and the measured timings (stage 6).

## 9. What the injector does not do
No class is conditioned on the measure, on another class, or on the patient's outcome; no edit touches a segment outside its row; no run reads a
holdout seed before the core grid is reported; nothing in this file changes after the tag.

Amendment 2026-12-13 (before the freeze tag): timezone sub-form (b) was first written as one wrong receiver zone for the whole feed, which has no severity and would require a full reconversion per run row. It is now graded: the injector samples eligible messages at the severity, records a manifest row (op "zone", before America/New_York, after America/Los_Angeles) per sampled message, writes every message of a touched folder unchanged, and lists the sampled files in zone_wrong.txt; the runner converts the sampled files under the wrong zone and the rest under the right one into one output tree. Inversion is the identity for these rows (no byte changes), checked by the same byte comparison. Reason: a feed-wide wrong zone is one defect at 100% severity; sampling it per message lets the three severities apply to every class.
