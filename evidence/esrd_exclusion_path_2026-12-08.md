# Why the ESRD procedure exclusion cannot be reached by PR1 through a published converter (2026-12-08)

1. Matching codes in Synthea-direct (computed from pkgs/cms165_ecqm-fhir-update-2025.json and pkgs/synthea/trim_all over the 121 patients whose
   "End Stage Renal Disease Procedures" definition died in the round trip): every one of the 121 matches SNOMED 265764009 (renal dialysis) in
   "Dialysis Services" (53 codes: 44 SNOMED, 7 CPT, 2 HCPCS); 33 of them also match SNOMED 70536003 in "Kidney Transplant" (23 codes: 13 SNOMED,
   3 CPT, 6 ICD-10-PCS, 1 HCPCS). VSAC canonicals in this bundle: HCPCS http://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets; ICD-10-PCS
   http://www.cms.gov/Medicare/Coding/ICD10; CPT http://www.ama-assn.org/go/cpt. So a SNOMED PR1-3 with the converter's working SCT mapping would
   carry the right code and system; a HCPCS-coded exclusion would not match through LinuxForHealth 1.0.19 (its HCPCS URL is terminology.hl7.org).
2. The measure requires status: Status-1.15.000.cql, isProcedurePerformed = Proc P where P.status ~ 'completed' (CMS165 line 74 applies it).
3. The V2-to-FHIR IG STU1, ConceptMap segment-pr1-to-procedure (opened 2026-12-08; to be stamped in references/verified.md by the author):
   PR1-3 -> code, PR1-5 -> performedDateTime, PR1-6 -> category, PR1-19 -> identifier (the IG's own mapping); Procedure.status: "The value
   mapping depends on the message context where the PR1 is used and to be determined by the implementer"; if unclear, "unknown".
4. Both converters use the fallback: LinuxForHealth 1.0.19 status constant "unknown" (Procedure.yml); Microsoft FHIR-Converter "unknown" unless
   PR1-20 = D (entered-in-error). Therefore, through either converter, a PR1 never satisfies isProcedurePerformed, with or without its code.

Consequence for the A/D decision (session 8): a stage 4b rule 3 would need (a) code and date, which are the IG's own mapping, and (b) a status
determination, which the IG delegates to the implementer. (b) is either a declared receiver policy ("an event message reporting a dated procedure
is a completed procedure"), stated and counted, or a line the project does not cross (option D: exclusion-bearing resources through a declared
clean side channel). The independent reviewer's bright line ("fixed values only the IG's own") would exclude (b) as written; the IG's text invites
it. Author decides, with both readings on the table. Either way this is a prespecified structural-loss row: "procedure status is left to the
implementer by the IG, set to unknown by both converters, and required to be completed by the measure."
