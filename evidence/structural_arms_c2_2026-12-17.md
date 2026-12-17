# Structural rows on the second converter arm c2+ beside the first converter's (PROTOCOL H5 order of work, item 2)

Run 2026-12-17 17:57 to 22:06 UTC, HEAD 3dc327a, author template v3 (e6e96e69...), scripts/run_structural_arms_c2.sh; full log
evidence/run_structural_arms_c2_2026-12-17.log. Predictions were written in the script header before the run. First converter's rows:
evidence/structural_arms_2026-12-13.md (native row: run cm2, 2026-12-12). Same generator, receiver and engine; 513,875 messages in each
stream, 0 conversion failures; inverse check PASS in all three c2+ rows.

| row | first converter | c2+ | patient classes against direct scoring (c2+) | prediction met |
|---|---|---|---|---|
| arm B: PV1-4 without a code system (label c2sB) | IPP 0 on both measures | CMS165 IPP 0 DEN 0 DENEX 0 NUM 0; CMS122 IPP 0 DEN 0 DENEX 0 NUM 0 | CMS165 19,968 identical, 2,513 IPP lost; CMS122 21,048 identical, 1,433 IPP lost (the first converter's counts) | yes |
| SPM-absent: lab ORU without SPM (label c2sSPM) | CMS165 unchanged; CMS122 NUM 1399, routes 0/0/1399 | CMS165 2513/2513/245/1470; CMS122 1433/1433/34/1399, routes 0/0/1399 | CMS165 22,481 identical; CMS122 21,425 identical, 1,056 numerator differs (the first converter's counts) | yes |
| native chronic-diagnosis: rule 3 skipped (label c2nat; NO_RULE3=1 on the c2+ clean conversion) | CMS122 IPP 0 of 1433; CMS165 unchanged | CMS165 2513/2513/245/1470; CMS122 IPP 0 DEN 0 DENEX 0 NUM 0; rule3_applied 0 | CMS165 22,481 identical; CMS122 21,048 identical, 1,433 IPP lost | yes |

R-step counts, as each row implies: arm B has no R4 count (no PV1-4 system to clear); SPM-absent has no R7 category (64,656 Observations
skipped, no SPM-4); the native row re-assembles the clean conversion (R steps as in the gate).
Reading (the converter-versus-layer question PROTOCOL places on these rows): each of the three structural losses is identical, patient for
patient, under two independent converters, so it belongs to the layer (generator representation and receiver conventions), not to either
converter. Timing: arm B 5,591 s; SPM-absent 6,152 s; native 3,242 s.
