# TZb graded conversion check, 2026-12-13 (scripts/check_tzb_stage.sh)

Sample: first 30 patient folders of pkgs/v2/cm3/A copied to /tmp/tzb/src; scripts/inject.py --cls TZb --severity 0.5 --seed 7.
Eligible messages (in-year OBX-14, PV1-44/45 or EVN-2) 366; sampled 183; touched folders 23; manifest rows 183 (op zone).
Inversion (scripts/invert_injection.py): 718 files byte-identical, RESULT PASS (zone rows change no byte).
Conversion: 183 files under America/Los_Angeles, 535 under America/New_York, 0 failed, one output tree.
Offsets in converted effectiveDateTime/start/end: sampled files -07:00 (130) and -08:00 (53) only; unsampled -04:00 (365) and -05:00 (171) only.
RESULT PASS. Design and reason: protocol/injector-spec.md amendment 2026-12-13.
