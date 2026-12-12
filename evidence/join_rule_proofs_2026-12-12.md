# Stage 4d join-rule proofs, 2026-12-12 (PROTOCOL.md "Stage 4d join rule"; expectations written before the run)

Code: scripts/assemble_patient.py rewritten to the join rule (every delivered Patient kept; identity groups by identifier equality and
Patient.link "replaces" from an applied A40; one bundle per group named by the primary identifier; side channel looks up the Synthea
index for every identifier value in the group and nothing else). Regression first: run jr1 (same converter output as gate 1, label
rt_jr1_A): IPP 2513 DEN 2513 DENEX 245 NUM 1470, rate 0.6481; 22,481/22,481 identical in membership to the direct run and
22,481/22,481 identical in canonical form to g2s; inverse PASS; 501,029 delivered Patients in 22,481 groups, 0 retired, 0 source misses.
Fixtures: scripts/make_join_proofs.py from real generator output (P = 01e20fd0-ffaa-8be9-0592-ece85770f639, ESRD exclusion, 139
messages; Q = 84a838ee-ead3-d319-800c-e8a5fc7cf6ca, numerator, 23 messages); tests/join_proofs/v2; runner scripts/run_join_proofs.sh;
converter 1.0.19 (580 messages, 0 failed); engine fqm-execution 1.8.6, CMS165 under the pinned manifest. Folder names differ from the
MRNs in cases 2 to 4.

| case | expected (written first) | observed | result |
|---|---|---|---|
| 1 clean | 1 group; side-channel sources 1; IPP 1 DEN 1 DENEX 1 NUM 0 | identifiers [P]; sources 1; 617 resources (Procedure 330, MedicationRequest 287); 116 encounters; 2 BP panels; 1/1/1/0 | match |
| 2 missing DOB (PID-7 blank) | identifiers [P]; side channel attaches with the same counts; IPP 0 by the age test | sources 1; 617 resources; IPP 0 DEN 0 DENEX 0 NUM 0 | match |
| 3 wrongful merge (P + Q + A40 PID-3 = P, MRG-1 = Q) | 1 group [P, Q]; 1 retired Patient; sources 2; one scored patient P with DENEX 1; no scored Q | identifiers [P, Q]; 164 delivered Patients, 1 retired; sources 2; 701 resources (Procedure 400, MedicationRequest 301); 119 encounters; 3 BP panels; one bundle; 1/1/1/0 | match |
| 4 unmerged duplicate (P's 2 ORU messages as P-2, no A40) | 2 groups; P: sources 1, DENEX 1, no BP; P-2: sources 0, missing 1, no exclusion, IPP 0 | P: 137 delivered, sources 1, 617 resources, 0 BP panels, 1/1/1/0; P-2: 2 delivered, sources 0, missing 1, 0 resources, 2 BP panels, 0/0/0/0 | match |

Conclusion: the side channel joins on the delivered identity only. A merge carries the absorbed patient's exclusion data to the survivor;
a split leaves the fragment without it; a missing DOB leaves the exclusion path untouched (its IPP effect is the DOB class's own).
H1's exclusion component is LIVE. Freeze-order item 1 (reviewer, 2026-12-10): done.
Apparatus note: assembly time rose from 1145 s to 2585 s on the first join-rule run because the source index was reloaded per group;
cached at module level after the proofs (no result depends on it).
