# Behaviour probes on the second converter (2026-12-17, HEAD b1af5b0, author template e6e96e6946e754e2)

## v2_probe_pv14
```
staged v1_sct_2.5.1.hl7 -> P0/0000_adt_A01.hl7
staged v1_sct_2.8.hl7 -> P0/0001_adt_A01.hl7
staged v2_url_2.5.1.hl7 -> P0/0002_adt_A01.hl7
staged v2_url_2.8.hl7 -> P0/0003_adt_A01.hl7
staged v3_alt_triplet_2.5.1.hl7 -> P0/0004_adt_A01.hl7
staged v3_alt_triplet_2.8.hl7 -> P0/0005_adt_A01.hl7
staged v4_snm_2.5.1.hl7 -> P0/0006_adt_A01.hl7
staged v4_snm_2.8.hl7 -> P0/0007_adt_A01.hl7
staged v5_both_2.5.1.hl7 -> P0/0008_adt_A01.hl7
staged v5_both_2.8.hl7 -> P0/0009_adt_A01.hl7
--- first converter
converted 10 ok, 0 failed, zone America/New_York, out /tmp/c2bp_c1/v2_probe_pv14
v1_sct_2.5.1.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
v1_sct_2.8.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
v2_url_2.5.1.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
v2_url_2.8.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
v3_alt_triplet_2.5.1.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=- status=finished
v3_alt_triplet_2.8.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=- status=finished
v4_snm_2.5.1.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
v4_snm_2.8.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
v5_both_2.5.1.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
v5_both_2.8.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
ADT_A01: in 10 out 10
--- second converter raw (before R steps)
ADT_A01/P0_0000_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress
ADT_A01/P0_0001_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress
ADT_A01/P0_0002_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/snomed.info/sct|185349003 status=in-progress
ADT_A01/P0_0003_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/snomed.info/sct|185349003 status=in-progress
ADT_A01/P0_0004_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress
ADT_A01/P0_0005_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress
ADT_A01/P0_0006_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNM|185349003 status=in-progress
ADT_A01/P0_0007_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNM|185349003 status=in-progress
ADT_A01/P0_0008_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003,example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress
ADT_A01/P0_0009_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003,example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress
--- c2+ (after R steps)
P0/0000_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0001_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0002_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0003_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0004_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0005_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0006_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0007_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0008_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003,NONE|185349003 status=finished
P0/0009_adt_A01.json :: Patient ids=[('P0001', None)] link=[] | Encounter type=NONE|185349003,NONE|185349003 status=finished
```

## v2_probe_session10
```
staged obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.hl7 -> obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0000_oru_R01.hl7
staged obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.hl7 -> obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0001_oru_R01.hl7
staged obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.hl7 -> obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0002_oru_R01.hl7
staged obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.hl7 -> obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0003_oru_R01.hl7
staged obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.hl7 -> obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0004_oru_R01.hl7
staged obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.hl7 -> obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0005_oru_R01.hl7
staged obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.hl7 -> obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536/0006_oru_R01.hl7
staged obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.hl7 -> obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536/0007_oru_R01.hl7
staged obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.hl7 -> obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536/0008_oru_R01.hl7
staged obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.hl7 -> obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536/0009_oru_R01.hl7
staged obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.hl7 -> obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536/0010_oru_R01.hl7
staged obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.hl7 -> obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536/0011_oru_R01.hl7
staged obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.hl7 -> obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536/0012_oru_R01.hl7
staged obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.hl7 -> obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536/0013_oru_R01.hl7
staged obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.hl7 -> obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536/0014_oru_R01.hl7
staged obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.hl7 -> obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536/0015_oru_R01.hl7
staged obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.hl7 -> obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536/0016_oru_R01.hl7
staged obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.hl7 -> obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536/0017_oru_R01.hl7
staged obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.hl7 -> obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0018_oru_R01.hl7
staged obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.hl7 -> obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0019_oru_R01.hl7
staged obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.hl7 -> obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0020_oru_R01.hl7
staged obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.hl7 -> obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0021_oru_R01.hl7
staged obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.hl7 -> obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0022_oru_R01.hl7
staged obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.hl7 -> obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536/0023_oru_R01.hl7
staged obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.hl7 -> obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536/0024_oru_R01.hl7
staged obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.hl7 -> obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536/0025_oru_R01.hl7
staged obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.hl7 -> obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536/0026_oru_R01.hl7
staged obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.hl7 -> obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536/0027_oru_R01.hl7
staged obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.hl7 -> obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536/0028_oru_R01.hl7
staged obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.hl7 -> obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536/0029_oru_R01.hl7
staged prb_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.hl7 -> prb_SCT__f8ec1799-299f-14fa-1154-0999f45b3536/0030_ppr_PC1.hl7
staged prb_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.hl7 -> prb_SCT__f8ec1799-299f-14fa-1154-0999f45b3536/0031_ppr_PC1.hl7
staged prb_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.hl7 -> prb_SCT__f8ec1799-299f-14fa-1154-0999f45b3536/0032_ppr_PC1.hl7
staged prb_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.hl7 -> prb_SNM__f8ec1799-299f-14fa-1154-0999f45b3536/0033_ppr_PC1.hl7
staged prb_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.hl7 -> prb_SNM__f8ec1799-299f-14fa-1154-0999f45b3536/0034_ppr_PC1.hl7
staged prb_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.hl7 -> prb_SNM__f8ec1799-299f-14fa-1154-0999f45b3536/0035_ppr_PC1.hl7
staged prb_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.hl7 -> prb_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536/0036_ppr_PC1.hl7
staged prb_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.hl7 -> prb_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536/0037_ppr_PC1.hl7
staged prb_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.hl7 -> prb_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536/0038_ppr_PC1.hl7
staged pv1_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.hl7 -> pv1_SCT__f8ec1799-299f-14fa-1154-0999f45b3536/0039_adt_A04.hl7
staged pv1_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.hl7 -> pv1_SCT__f8ec1799-299f-14fa-1154-0999f45b3536/0040_adt_A04.hl7
staged pv1_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.hl7 -> pv1_SCT__f8ec1799-299f-14fa-1154-0999f45b3536/0041_adt_A04.hl7
staged pv1_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.hl7 -> pv1_SNM__f8ec1799-299f-14fa-1154-0999f45b3536/0042_adt_A04.hl7
staged pv1_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.hl7 -> pv1_SNM__f8ec1799-299f-14fa-1154-0999f45b3536/0043_adt_A04.hl7
staged pv1_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.hl7 -> pv1_SNM__f8ec1799-299f-14fa-1154-0999f45b3536/0044_adt_A04.hl7
staged pv1_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.hl7 -> pv1_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536/0045_adt_A04.hl7
staged pv1_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.hl7 -> pv1_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536/0046_adt_A04.hl7
staged pv1_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.hl7 -> pv1_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536/0047_adt_A04.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0048_adt_A04.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0049_adt_A04.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0050_adt_A04.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0051_ppr_PC1.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0052_ppr_PC1.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0053_ppr_PC1.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0054_oru_R01.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0055_oru_R01.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0056_oru_R01.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0057_oru_R01.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0058_oru_R01.hl7
staged zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.hl7 -> zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536/0059_oru_R01.hl7
--- first converter
converted 60 ok, 0 failed, zone America/New_York, out /tmp/c2bp_c1/v2_probe_session10
obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.json :: Observation cat=- code=urn:id:99LOINC|8480-6 status=final | Observation cat=- code=urn:id:99LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.json :: Observation cat=- code=urn:id:99LOINC|8480-6 status=final | Observation cat=- code=urn:id:99LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.json :: Observation cat=- code=urn:id:99LOINC|8480-6 status=final | Observation cat=- code=urn:id:99LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.json :: Observation cat=- code=urn:id:99LOINC|8480-6 status=final | Observation cat=- code=urn:id:99LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.json :: Observation cat=- code=urn:id:99LOINC|8480-6 status=final | Observation cat=- code=urn:id:99LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_99LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.json :: Observation cat=- code=urn:id:99LOINC|8480-6 status=final | Observation cat=- code=urn:id:99LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LN/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.json :: Observation cat=- code=urn:id:LNC|8480-6 status=final | Observation cat=- code=urn:id:LNC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.json :: Observation cat=- code=urn:id:LNC|8480-6 status=final | Observation cat=- code=urn:id:LNC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.json :: Observation cat=- code=urn:id:LNC|8480-6 status=final | Observation cat=- code=urn:id:LNC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.json :: Observation cat=- code=urn:id:LNC|8480-6 status=final | Observation cat=- code=urn:id:LNC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.json :: Observation cat=- code=urn:id:LNC|8480-6 status=final | Observation cat=- code=urn:id:LNC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LNC/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.json :: Observation cat=- code=urn:id:LNC|8480-6 status=final | Observation cat=- code=urn:id:LNC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.json :: Observation cat=- code=urn:id:LOINC|8480-6 status=final | Observation cat=- code=urn:id:LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.json :: Observation cat=- code=urn:id:LOINC|8480-6 status=final | Observation cat=- code=urn:id:LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.json :: Observation cat=- code=urn:id:LOINC|8480-6 status=final | Observation cat=- code=urn:id:LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.json :: Observation cat=- code=urn:id:LOINC|8480-6 status=final | Observation cat=- code=urn:id:LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.json :: Observation cat=- code=urn:id:LOINC|8480-6 status=final | Observation cat=- code=urn:id:LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_LOINC/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.json :: Observation cat=- code=urn:id:LOINC|8480-6 status=final | Observation cat=- code=urn:id:LOINC|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
obx_v3loinc/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
prb_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|37320007 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished
prb_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|224299000 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
prb_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|162864005 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
prb_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|37320007 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished
prb_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|224299000 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
prb_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|162864005 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
prb_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=urn:id:SNOMED|37320007 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished
prb_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=urn:id:SNOMED|224299000 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
prb_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=urn:id:SNOMED|162864005 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
pv1_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SCT/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SNM/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
pv1_SNOMED/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0000_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0001_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0002_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0202_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|37320007 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0203_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|224299000 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0204_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|162864005 clin=active ver=confirmed | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0216_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0217_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0218_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0219_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0220_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
zone_clean/f8ec1799-299f-14fa-1154-0999f45b3536/0221_oru_R01.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=finished
ADT_A04: in 12 out 12
ORU_R01: in 36 out 36
PPR_PC1: in 12 out 12
--- second converter raw (before R steps)
ADT_A04/pv1_SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0039_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=in-progress
ADT_A04/pv1_SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0040_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=in-progress
ADT_A04/pv1_SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0041_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=in-progress
ADT_A04/pv1_SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0042_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNM|448337001 status=in-progress
ADT_A04/pv1_SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0043_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNM|448337001 status=in-progress
ADT_A04/pv1_SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0044_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNM|448337001 status=in-progress
ADT_A04/pv1_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0045_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|448337001 status=in-progress
ADT_A04/pv1_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0046_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|448337001 status=in-progress
ADT_A04/pv1_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0047_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|448337001 status=in-progress
ADT_A04/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0048_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=in-progress
ADT_A04/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0049_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=in-progress
ADT_A04/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0050_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=in-progress
ORU_R01/obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0000_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0001_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0002_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0003_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0004_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0005_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0012_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0013_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0014_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0015_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0016_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0017_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536_0006_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536_0007_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536_0008_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536_0009_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536_0010_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LN__f8ec1799-299f-14fa-1154-0999f45b3536_0011_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0018_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0019_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0020_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0021_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0022_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0023_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0024_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0025_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0026_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0027_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0028_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/obx_v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0029_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0054_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0055_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0056_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0057_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0058_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
ORU_R01/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0059_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|448337001 status=finished
PPR_PC1/prb_SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0030_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|37320007 clin=active ver=confirmed
PPR_PC1/prb_SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0031_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|224299000 clin=active ver=confirmed
PPR_PC1/prb_SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0032_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|162864005 clin=active ver=confirmed
PPR_PC1/prb_SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0033_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|37320007 clin=active ver=confirmed
PPR_PC1/prb_SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0034_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|224299000 clin=active ver=confirmed
PPR_PC1/prb_SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0035_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|162864005 clin=active ver=confirmed
PPR_PC1/prb_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0036_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|37320007 clin=active ver=confirmed
PPR_PC1/prb_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0037_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|224299000 clin=active ver=confirmed
PPR_PC1/prb_SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0038_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|162864005 clin=active ver=confirmed
PPR_PC1/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0051_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|37320007 clin=active ver=confirmed
PPR_PC1/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0052_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|224299000 clin=active ver=confirmed
PPR_PC1/zone_clean__f8ec1799-299f-14fa-1154-0999f45b3536_0053_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|162864005 clin=active ver=confirmed
--- c2+ (after R steps)
obx/99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0000_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0001_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0002_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0003_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0004_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/99LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0005_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/99LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0012_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0013_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0014_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0015_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0016_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LNC__f8ec1799-299f-14fa-1154-0999f45b3536_0017_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LNC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LN__f8ec1799-299f-14fa-1154-0999f45b3536_0006_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LN__f8ec1799-299f-14fa-1154-0999f45b3536_0007_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LN__f8ec1799-299f-14fa-1154-0999f45b3536_0008_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LN__f8ec1799-299f-14fa-1154-0999f45b3536_0009_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LN__f8ec1799-299f-14fa-1154-0999f45b3536_0010_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LN__f8ec1799-299f-14fa-1154-0999f45b3536_0011_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0018_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0019_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0020_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0021_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0022_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/LOINC__f8ec1799-299f-14fa-1154-0999f45b3536_0023_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/LOINC|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0024_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0025_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0026_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0027_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0028_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=NONE|448337001 status=finished
obx/v3loinc__f8ec1799-299f-14fa-1154-0999f45b3536_0029_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8480-6 status=final | Observation cat=- code=example.com/v2-to-fhir-converter/CodeSystem/v3-loinc|8462-4 status=final | Encounter type=NONE|448337001 status=finished
prb/SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0030_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|37320007 clin=active ver=confirmed
prb/SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0031_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|224299000 clin=active ver=confirmed
prb/SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0032_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|162864005 clin=active ver=confirmed
prb/SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0033_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|37320007 clin=active ver=confirmed
prb/SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0034_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|224299000 clin=active ver=confirmed
prb/SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0035_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=terminology.hl7.org/CodeSystem/snm|162864005 clin=active ver=confirmed
prb/SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0036_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|37320007 clin=active ver=confirmed
prb/SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0037_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|224299000 clin=active ver=confirmed
prb/SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0038_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=example.com/v2-to-fhir-converter/CodeSystem/SNOMED|162864005 clin=active ver=confirmed
pv1/SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0039_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0040_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SCT__f8ec1799-299f-14fa-1154-0999f45b3536_0041_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0042_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0043_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SNM__f8ec1799-299f-14fa-1154-0999f45b3536_0044_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0045_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0046_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
pv1/SNOMED__f8ec1799-299f-14fa-1154-0999f45b3536_0047_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0048_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0049_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0050_adt_A04.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|448337001 status=in-progress
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0051_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|185347001 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|37320007 clin=active ver=confirmed
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0052_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|224299000 clin=active ver=confirmed
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0053_ppr_PC1.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Encounter type=NONE|162673000 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|162864005 clin=active ver=confirmed
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0054_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0055_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0056_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0057_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0058_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
zone/clean__f8ec1799-299f-14fa-1154-0999f45b3536_0059_oru_R01.json :: Patient ids=[('f8ec1799-299f-14fa-1154-0999f45b3536', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|448337001 status=finished
```

## v2_probe_converter
```
staged p1_pr1_c4.hl7 -> P0/0000_adt_A04.hl7
staged p1_pr1_cptm.hl7 -> P0/0001_adt_A04.hl7
staged p1_pr1_sct.hl7 -> P0/0002_adt_A04.hl7
staged p2_rde_rxn.hl7 -> P0/0003_rde_O11.hl7
staged p2_rde_rxnorm.hl7 -> P0/0004_rde_O11.hl7
staged p2_rde_v3.hl7 -> P0/0005_rde_O11.hl7
staged p3_orm_order.hl7 -> P0/0006_orm_O01.hl7
staged p3_oru_result.hl7 -> P0/0007_oru_R01.hl7
staged p4_oru_phq_cwe.hl7 -> P0/0008_oru_R01.hl7
staged p5_pid_race_in1.hl7 -> P0/0009_adt_A04.hl7
--- first converter
converted 10 ok, 0 failed, zone America/New_York, out /tmp/c2bp_c1/v2_probe_converter
p1_pr1_c4.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p1_pr1_cptm.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p1_pr1_sct.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p2_rde_rxn.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p2_rde_rxnorm.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p2_rde_v3.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p3_orm_order.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p3_oru_result.json :: Observation cat=- code=loinc.org|8480-6 status=final | Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p4_oru_phq_cwe.json :: Observation cat=- code=loinc.org|44261-6 status=final | Observation cat=- code=loinc.org|73832-8 status=final | Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
p5_pid_race_in1.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
ADT_A04: in 4 out 4
ORM_O01: in 1 out 1
ORU_R01: in 2 out 2
RDE_O11: in 3 out 3
--- second converter raw (before R steps)
ADT_A04/P0_0000_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress | Procedure status=unknown code=www.ama-assn.org/go/cpt|90937
ADT_A04/P0_0001_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress | Procedure status=unknown code=example.com/v2-to-fhir-converter/CodeSystem/CPTM|90937
ADT_A04/P0_0002_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress | Procedure status=unknown code=snomed.info/sct|302497006
ADT_A04/P0_0009_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=in-progress
ORM_O01/P0_0006_orm_O01.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished
ORU_R01/P0_0007_oru_R01.json :: Patient ids=[('PROBE-0001', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished
ORU_R01/P0_0008_oru_R01.json :: Patient ids=[('PROBE-0001', None)] link=[] | Observation cat=- code=loinc.org|44261-6 status=final | Observation cat=- code=loinc.org|73832-8 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished
RDE_O11/P0_0003_rde_O11.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished
RDE_O11/P0_0004_rde_O11.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished
RDE_O11/P0_0005_rde_O11.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished
--- c2+ (after R steps)
P0/0000_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished | Procedure status=unknown code=www.ama-assn.org/go/cpt|90937
P0/0001_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished | Procedure status=unknown code=example.com/v2-to-fhir-converter/CodeSystem/CPTM|90937
P0/0002_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished | Procedure status=unknown code=snomed.info/sct|302497006
P0/0003_rde_O11.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0004_rde_O11.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0005_rde_O11.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0006_orm_O01.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
P0/0007_oru_R01.json :: Patient ids=[('PROBE-0001', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Encounter type=NONE|185349003 status=finished
P0/0008_oru_R01.json :: Patient ids=[('PROBE-0001', None)] link=[] | Observation cat=- code=loinc.org|44261-6 status=final | Observation cat=- code=loinc.org|73832-8 status=final | Encounter type=NONE|185349003 status=finished
P0/0009_adt_A04.json :: Patient ids=[('PROBE-0001', None)] link=[] | Encounter type=NONE|185349003 status=finished
```

## v2_probe_prb_branches
```
staged B00_ppr_PC1.hl7 -> P0/0000_ppr_PC1.hl7
staged B01_ppr_PC1.hl7 -> P0/0001_ppr_PC1.hl7
staged B02_ppr_PC1.hl7 -> P0/0002_ppr_PC1.hl7
staged B03_ppr_PC1.hl7 -> P0/0003_ppr_PC1.hl7
staged B04_ppr_PC1.hl7 -> P0/0004_ppr_PC1.hl7
staged B05_ppr_PC1.hl7 -> P0/0005_ppr_PC1.hl7
staged B06_ppr_PC1.hl7 -> P0/0006_ppr_PC1.hl7
staged B07_ppr_PC1.hl7 -> P0/0007_ppr_PC1.hl7
staged B08_ppr_PC1.hl7 -> P0/0008_ppr_PC1.hl7
staged B09_ppr_PC1.hl7 -> P0/0009_ppr_PC1.hl7
staged B10_ppr_PC1.hl7 -> P0/0010_ppr_PC1.hl7
staged B11_ppr_PC1.hl7 -> P0/0011_ppr_PC1.hl7
staged B12_ppr_PC1.hl7 -> P0/0012_ppr_PC1.hl7
staged B13_ppr_PC1.hl7 -> P0/0013_ppr_PC1.hl7
staged B14_ppr_PC1.hl7 -> P0/0014_ppr_PC1.hl7
staged B15_ppr_PC1.hl7 -> P0/0015_ppr_PC1.hl7
staged B16_ppr_PC1.hl7 -> P0/0016_ppr_PC1.hl7
--- first converter
converted 17 ok, 0 failed, zone America/New_York, out /tmp/c2bp_c1/v2_probe_prb_branches
B00_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B01_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B02_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=- ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B03_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B04_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=inactive ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B05_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=- | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B06_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=- | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B07_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=entered-in-error | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B08_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|encounter-diagnosis code=- clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B09_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B10_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B11_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B12_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B13_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B14_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B15_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
B16_ppr_PC1.json :: Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed | Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished
PPR_PC1: in 17 out 17
--- second converter raw (before R steps)
PPR_PC1/P0_0000_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0001_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed
PPR_PC1/P0_0002_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=- ver=confirmed
PPR_PC1/P0_0003_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed
PPR_PC1/P0_0004_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=inactive ver=confirmed
PPR_PC1/P0_0005_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=-
PPR_PC1/P0_0006_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=-
PPR_PC1/P0_0007_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=entered-in-error
PPR_PC1/P0_0008_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|encounter-diagnosis code=- clin=active ver=confirmed
PPR_PC1/P0_0009_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0010_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0011_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0012_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0013_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0014_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0015_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
PPR_PC1/P0_0016_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed
--- c2+ (after R steps)
P0/0000_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0001_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed
P0/0002_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=- ver=confirmed
P0/0003_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed
P0/0004_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=inactive ver=confirmed
P0/0005_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=-
P0/0006_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=-
P0/0007_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=entered-in-error
P0/0008_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|encounter-diagnosis code=- clin=active ver=confirmed
P0/0009_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0010_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0011_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0012_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0013_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0014_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0015_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed
P0/0016_ppr_PC1.json :: Patient ids=[('P0042', None)] link=[] | Encounter type=NONE|185349003 status=finished | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=active ver=confirmed | Condition cat=terminology.hl7.org/CodeSystem/condition-category|problem-list-item code=snomed.info/sct|38341003 clin=resolved ver=confirmed
```

## v2_probe_spm4
```
staged with_spm4.hl7 -> P0/0000_oru_R01.hl7
staged without_spm4.hl7 -> P0/0001_oru_R01.hl7
--- first converter
converted 2 ok, 0 failed, zone America/New_York, out /tmp/c2bp_c1/v2_probe_spm4
with_spm4.json :: Observation cat=terminology.hl7.org/CodeSystem/observation-category|laboratory code=loinc.org|4548-4 status=final | Patient ids=[('000b4426-e1b6-66f1-580e-d196c60674d4', None)] link=[] | Encounter type=NONE|162673000 status=finished
without_spm4.json :: Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Patient ids=[('00036a7f-8494-70a2-ec10-1167e83f1ac7', None)] link=[] | Encounter type=NONE|162673000 status=finished
ORU_R01: in 2 out 2
--- second converter raw (before R steps)
ORU_R01/P0_0000_oru_R01.json :: Patient ids=[('000b4426-e1b6-66f1-580e-d196c60674d4', None)] link=[] | Observation cat=- code=loinc.org|4548-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished
ORU_R01/P0_0001_oru_R01.json :: Patient ids=[('00036a7f-8494-70a2-ec10-1167e83f1ac7', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=example.com/v2-to-fhir-converter/CodeSystem/SCT|162673000 status=finished
--- c2+ (after R steps)
P0/0000_oru_R01.json :: Patient ids=[('000b4426-e1b6-66f1-580e-d196c60674d4', None)] link=[] | Observation cat=terminology.hl7.org/CodeSystem/observation-category|laboratory code=loinc.org|4548-4 status=final | Encounter type=NONE|162673000 status=finished
P0/0001_oru_R01.json :: Patient ids=[('00036a7f-8494-70a2-ec10-1167e83f1ac7', None)] link=[] | Observation cat=- code=loinc.org|8480-6 status=final | Observation cat=- code=loinc.org|8462-4 status=final | Encounter type=NONE|162673000 status=finished
```

## v2_probe_a40
```
staged 0000_adt_A04.hl7 -> P0/0000_adt_A04.hl7
staged 0001_adt_A04.hl7 -> P0/0001_adt_A04.hl7
staged 0002_adt_A40.hl7 -> P0/0002_adt_A40.hl7
--- first converter
converted 3 ok, 0 failed, zone America/New_York, out /tmp/c2bp_c1/v2_probe_a40
0000_adt_A04.json :: Patient ids=[('S0043', None)] link=[] | Encounter type=- status=arrived
0001_adt_A04.json :: Patient ids=[('A0044', None)] link=[] | Encounter type=- status=arrived
0002_adt_A40.json :: Patient ids=[('S0043', None), ('A0044', 'old')] link=['replaces'] | Patient ids=[('A0044', 'old')] link=['replaced-by']
ADT_A04: in 2 out 2
ADT_A40: in 1 out 1
--- second converter raw (before R steps)
ADT_A04/P0_0000_adt_A04.json :: Patient ids=[('S0043', None)] link=[] | Encounter type=- status=in-progress
ADT_A04/P0_0001_adt_A04.json :: Patient ids=[('A0044', None)] link=[] | Encounter type=- status=in-progress
ADT_A40/P0_0002_adt_A40.json :: Linkage [('source', 'S0043'), ('historical', 'A0044')]
--- c2+ (after R steps)
P0/0000_adt_A04.json :: Patient ids=[('S0043', None)] link=[] | Encounter type=- status=in-progress
P0/0001_adt_A04.json :: Patient ids=[('A0044', None)] link=[] | Encounter type=- status=in-progress
P0/0002_adt_A40.json :: Linkage [('source', 'S0043'), ('historical', 'A0044')]
```

## Summary of the five behaviours (first converter / second converter raw / c2+ after R steps)

1. PV1-4 system. First: Encounter.type coding with no system (receiver rule 2 restores PV1-4.3). Second raw: placeholder system
   http://example.com/v2-to-fhir-converter/CodeSystem/<PV1-4.3>; Encounter.status in-progress on A01/A04. c2+: equal to the first on
   every v2_probe_pv14 and session-10 probe (R4 clears the placeholder; R6 sets finished from PV1-45). Variants the generated stream
   never uses: code in the alternate triplet (first writes no type, c2+ one); both triplets filled (second writes two codings).
2. PRB category and status. Equal on all 18 branch Conditions after template v3 (198 fields; evidence/prb_branch_probes_2026-12-17.txt).
   Session-10 code systems: SCT and SNM equal; an unknown name (SNOMED) becomes urn:id:SNOMED (first) and
   http://example.com/v2-to-fhir-converter/CodeSystem/SNOMED (second), neither canonical.
3. PR1 status. Second: Procedure status unknown, PR1-3 code read. First: status unknown, PR1-3 not read (pkgs/probe_out/session7b and
   session7c, evidence/practice_leads_2026-12-08.md P1); on the committed tests/v2_probe_converter PR1 probes the first makes no
   Procedure, because their MSH-9.3 is ADT_A04 (generic-parse fallback, found 2026-12-08). No PR1 in the generated stream;
   measure-read procedures come from the stage 4d side channel.
4. Observation category. With SPM-4 (HbA1c ORU): first laboratory; second raw none; c2+ laboratory (R7). Without SPM-4 (BP ORU): none
   in all three.
5. A40. First: Patient with the absorbed MRN as an old identifier and a replaces link; second: Linkage only. MRG under c2+ is a
   structural row (evidence/a40_probe_2026-12-17.txt; decisions-log 2026-12-17 12:35).

Also observed: an unknown OBX code-system name becomes urn:id:<name> (first) and http://example.com/v2-to-fhir-converter/CodeSystem/<name>
(second); neither is canonical, so the CS class (OBX-3.3 and OBR-4.3 LN to LNC) loses the reading under both converters. v3-loinc maps
to http://loinc.org in the first only; no defect class writes it.
Consequence for the c2 direction table: no probe gives a reason for a prediction different from the first converter's, except MRG
(structural).
