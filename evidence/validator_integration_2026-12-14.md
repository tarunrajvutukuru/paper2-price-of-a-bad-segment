# Validator integration (stage 6), 2026-12-14

Validator: HL7 FHIR validator_cli.jar 7.0.10 (Git a483447cc40f, built 2026-12-09), 205,987,178 bytes, sha256 prefix ffbde7e60e6a949a; downloaded
from the hapifhir/org.hl7.fhir.core latest release on 2026-12-14. Wrapper scripts/run_validator.sh (R4 4.0.1, -tx n/a, -Xmx6g).
Sample: five clean bundles of the mini arm (first five folders of cm3). Timings: level "r4" 7 s load + 22.5 s validation (cold JVM);
"uscore" 14 s load + 6.7 s; "qicore" 10 s load + 3.3 s. About 1 s per bundle warm, single-threaded.
Errors/warnings per bundle: r4 (183/60, 533/231, 841/373, 274/83, 812/378); uscore identical to r4; qicore (167/60, 453/231, 773/373,
262/83, 598/378).
Why identical and why fewer: the stage 4c meta.profile tags reference QI-Core profiles and the validator fetched them on its own at the newest
version in the "r4" and "uscore" runs (the output names qicore profiles in both), while the pinned QI-Core 6.0.0 run lacks the newer
Procedure.recorded extension requirement. Hence the three levels must be made by construction (PROTOCOL.md, H4 validation design).
Error kinds present in every clean bundle (converter and side-channel conventions, not defects): unknown ibm.com/fhir/cdm extensions
(process-timestamp, process-client-id, source-event-trigger, source-event-timestamp, source-record-id, source-record-type,
source-data-model-version); "UUIDs must be valid and lowercase" for urn:uuid:<nanoseconds>.<uuid>; "fullUrl must be an absolute URL" for the
side channel's relative fullUrls (Condition/ID, Encounter/ID, Organization/clinic); bdl-7 duplicate fullUrl and "Multiple matches in bundle
for reference Organization/clinic"; conditional Location references (Location?identifier=...). None affects scoring (fqm-execution resolves
references within the bundle); all cancel in the differential design.
Warnings seen: dom-6 narrative; identifier-type coding not in the IdentifierType value set; entry fullUrl vs reference mismatches.
