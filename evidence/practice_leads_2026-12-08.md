# Leads from a practice-knowledge review, 2026-12-08 (public standards and general professional experience only)

Status of every line: LEAD, unverified in this project. "Template reading" means the reviewer read the converter's mapping templates at tag
1.0.19 (commit 4e104e5631ca6a23bc22643f38101b8ef463c4f6) and ran nothing. Each becomes a fact only after a probe message runs through the
pinned converter (tests/v2_probe_*, evidence/) or the IG section is opened and stamped (protocol/references/verified.md). Nothing here is cited.

## Converter 1.0.19, template reading (probe each)
- P1. PR1 maps to Procedure with identifier, status "unknown" and subject only; PR1-3 (code) and PR1-5 (date) are not read. Wired into ADT A01/A03/A04/A08/A28/A31. If confirmed: CMS165 "End Stage Renal Disease Procedures", "Dialysis Services", "Kidney Transplant", hospice and palliative procedures cannot match through this converter; a structural loss of the PV1-4 kind. Decision for session 7 (see decisions-log): rule 3 repair from source PR1-3/5, or declare.
- P2. Code-system name lookup: C4 -> urn:id:C4 (only CPTM -> http://www.ama-assn.org/go/cpt); RXN and RXNORM unmapped (only v3-rxNorm -> the RxNorm URL); HCPCS/HPC -> terminology.hl7.org HCPCS URL (VSAC may use a different HCPCS canonical; check); SCT, LN, I10, I10P, NDC map correctly; a PCS code labelled I10 lands in the ICD-10-CM system.
- P3. ServiceRequest is created only from ORC in ORM^O01, PPR^PC1 and DFT^P03; ORU^R01 creates DiagnosticReport from OBR, no ServiceRequest; intent fixed to "order"; code from OBR-4; status from ORC-5 (empty -> unknown).
- P4. No DeviceRequest template; the only Device mapping is OBX-18. CMS165 "Frailty Device" cannot fire via DeviceRequest through this converter. Check whether the "Medical equipment used" Observation retrieve (ObservationScreeningAssessment) offers a v2-carried alternative (OBX CWE).
- P5. Supported messages: ADT A01/02/03/04/08/28/31/34/40, DFT^P03, MDM T02/04/06/08/10, OMP^O09, ORM^O01, OML^O21, ORU^R01, PPR PC1/2/3, RDE O11/O25, VXU^V04. Not supported: SIU, RAS, OMG^O19, REF. DFT^P03 converts without FT1 (charge-line CPT codes dropped).
- P6. Medications: RDE^O11 RXE-2 -> medicationCodeableConcept (RXO ignored in RDE); OMP/ORM use RXO-1; status from ORC-5 falling back to ORC-1 (NW -> active); intent "order"; authoredOn from RXE-32 falling back to ORC-9; no dose timing, no supply duration, validity period start only (ORC-15). CMS2's follow-up medication path uses a medication request period; a request with no end may not count. Test in the engine.
- P7. PV1-2 maps only E, I, P, O (EMER, IMP, PRENC, AMB); other values keep the code with no system. PV1-36 -> dischargeDisposition with no system (CMS165 hospice disposition value set is SNOMED; table 0112 codes would miss).
- P8. PID-10 -> a converter-local race extension, not US Core race; PID-22 not mapped; IN1 -> Coverage without Coverage.type. SDE-only effects, no rate effect.
- P9. OBX-2 = TX produces no Observation; a score sent as text becomes valueString.

## Standard and general practice (stamp the IG section before citing)
- S1. PV1-4 is Admission Type (table 0007: A, E, L, N, R, U, C), an IS field before v2.7; it is not a visit-type field and does not realistically carry CPT or SNOMED. Visit type, when sent, is a local mnemonic in PV1-4, PV1-18 or PV2-12. CPT visit codes (office visit, home health, telephone/online, ESRD monthly 90951 to 90970, hospice and palliative visits) travel in DFT^P03 FT1-25 or SIU AIS-3, neither of which this converter carries. Consequence: arm B is the realistic baseline; arm A's rule 2 repair is a best case that no real sender produces as coded PV1-4. Methods must say this.
- S2. PR1 is realistically filled on inpatient or surgical A03/A08 after coding, often days later; ambulatory feeds rarely send it. The same facts commonly appear as DG1 diagnoses (e.g. dialysis dependence, ESRD, transplant status, palliative encounter codes), DFT^P03 FT1 charge lines, or orders. PR1-3 code families for outpatient work are CPT/HCPCS; inpatient ICD-10-PCS; SNOMED rare. PR1-5 date, PR1-6 type (P/A/D); PR1-19 usually empty.
- S3. Ambulatory prescribing to third parties: RDE^O11 (RXE) most common; OMP^O09 (RXO) from v2.5. RAS/RXA is administration; VXU/RXA immunization. RxNorm ideal; NDC and vendor drug identifiers common.
- S4. Orders and referrals: ORM^O01 with ORC+OBR (v2.3 to 2.4); OMG^O19 from v2.5 (unsupported here); REF^I12 formal but rare (unsupported). Order vs result: ORC-1 NW/CA/DC and ORC-5 status with OBR-4 and no result OBX, versus ORU with OBR-25 and OBX values.
- S5. DME orders (walker, oxygen) have no practical v2 carrier; closest is ORM with a HCPCS E-code in OBR-4 or OBX-18.
- S6. CMS2 reads an Observation coded LOINC 73832-8 (adult) or 73831-0 (adolescent) whose value is SNOMED positive (428181000124104) or negative (428171000124102); a raw PHQ score (PHQ-2 total 55758-7, PHQ-9 total 44261-6) does not qualify; follow-up on the encounter date or up to 2 days after. Under the stage 4b rule, deriving "positive" from a score is inferring a fact and is not allowed; only a sent interpretation counts. Verify every code against the CQL and value sets before use.
- S7. Realistic receivers obtain medications, procedures and problem lists largely from CCD documents and claims rather than v2; one sentence in Limitations.

## Candidate defect classes (generic phenomena; not in scope unless admitted at item 4.4)
- Code-system name mislabel at the sender (C4 vs CPTM; RXNORM vs v3-rxNorm; SNOMED vs SCT; a PCS code tagged I10): the converter silently produces urn:id or the wrong system. Overlaps the core code-system-swap class; worth a sub-condition.
- Local procedure, drug, order or item codes in PR1-3, RXE-2, OBR-4, OBX-3.
- PR1-5 missing; PR1 repeated on every A08 resend without a stable PR1-19 (duplicate Procedures).
- No discontinue message, so an order stays active; O25 refills duplicating MedicationRequests; NDC 10 vs 11 digits.
- ORC-5 empty (status unknown); cancels never sent; a referral that exists only in a note (MDM -> DocumentReference).
- Score sent as text; OBX-11 status P vs F; free-text OBX-2 TX (no Observation at all).
- System-generated batch events posing as real clinical events; same-second resend duplicates; identity collision on name plus date of birth. (Generic descriptions only.)

## Immediate consequences
1. Session 7 opens with probes for P1 to P9, each with the expectation written first, before any generator work. P1 decides the shape of item 4.3.
2. The coverage matrix's "?" cells take their value from these probes; S1 goes into the matrix's encounter rows and into Methods (arm A as best case).
3. P2 fixes the clean arm's code-system names: the generator must use the names the converter maps (CPTM, v3-rxNorm, SCT, LN, I10, NDC); the realistic names (C4, RXNORM) belong to a defect sub-condition.
