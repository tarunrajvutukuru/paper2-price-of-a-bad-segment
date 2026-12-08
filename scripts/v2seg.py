"""Tiny field-safe HL7 v2 segment builder shared by probes and the generator. Fields are 1-indexed as in the standard."""
def seg(name, fields):
    """fields: dict {field_number: value}. Produces NAME|f1|f2|... up to the highest field set."""
    n = max(fields) if fields else 0
    return name + "|" + "|".join(str(fields.get(i, "")) for i in range(1, n + 1))

STRUCTURE = {("ADT", "A04"): "ADT_A01", ("ADT", "A08"): "ADT_A01", ("ADT", "A02"): "ADT_A02", ("ADT", "A03"): "ADT_A03",
             ("ADT", "A28"): "ADT_A05", ("ADT", "A31"): "ADT_A05", ("ADT", "A34"): "ADT_A30", ("ADT", "A40"): "ADT_A39",
             ("RDE", "O25"): "RDE_O11", ("PPR", "PC2"): "PPR_PC1", ("PPR", "PC3"): "PPR_PC1"}

def msh(msg_type, trigger, control_id, ts, version="2.8"):
    # MSH-1 is the field separator itself; MSH-2 encoding chars; so build by hand.
    # Version 2.8 by default: in 2.5.1 PV1-4 is an IS field and the converter keeps no code system for it;
    # from 2.7 it is CWE and the SCT identifier maps to http://snomed.info/sct (probe P1, 2026-12-07).
    # MSH-9.3 is the message STRUCTURE, which is not always <type>_<trigger>: A04 and A08 use ADT_A01 (HL7 v2 table 0354).
    # Found 2026-12-08 (session 7 probes): with ADT_A04 as the structure the parser falls back to a generic parse and grouped
    # segments (PROCEDURE/PR1, INSURANCE/IN1) are dropped; top-level segments still convert, so earlier runs were unaffected.
    structure = STRUCTURE.get((msg_type, trigger), f"{msg_type}_{trigger}")
    return f"MSH|^~\\&|SYNTH|CLINIC|FHIR|PAPER2|{ts}||{msg_type}^{trigger}^{structure}|{control_id}|P|{version}"

def pid(mrn, family, given, dob, sex):
    return seg("PID", {1: "1", 3: f"{mrn}^^^CLINIC^MR", 5: f"{family}^{given}", 7: dob, 8: sex})

def pv1(visit_id, start, end, pclass="O", enc_type=None):
    f = {1: "1", 2: pclass, 3: "CLINIC^^^CLINIC", 19: f"{visit_id}^^^CLINIC^VN", 44: start}
    if end: f[45] = end
    if enc_type: f[4] = enc_type          # Encounter.type <- PV1-4 (converter template)
    return seg("PV1", f)

def dg1(set_id, code, text, system, onset, dtype="F"):
    return seg("DG1", {1: str(set_id), 3: f"{code}^{text}^{system}", 5: onset, 6: dtype})

def obr(set_id, code, text, system, ts):
    return seg("OBR", {1: str(set_id), 4: f"{code}^{text}^{system}", 7: ts})

def obx(set_id, code, text, system, value, unit, ts, sub_id="", status="F"):
    return seg("OBX", {1: str(set_id), 2: "NM", 3: f"{code}^{text}^{system}", 4: sub_id, 5: str(value),
                       6: f"{unit}^{unit}^UCUM", 11: status, 14: ts})

def prb(set_id, code, text, system, onset, instance_id, status="active", verification="confirmed", action="AD", date="20240101", abatement=None):
    """PRB for a problem-list entry. PRB-14 -> Condition.clinicalStatus; PRB-13 -> verificationStatus; PRB-16 -> onset; PRB-9 -> abatement (converter template)."""
    f = {1: action, 2: date, 3: f"{code}^{text}^{system}", 4: instance_id, 13: verification, 14: status, 16: onset}
    if abatement: f[9] = abatement
    return seg("PRB", f)
