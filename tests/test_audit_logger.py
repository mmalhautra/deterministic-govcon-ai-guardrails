from src.audit_logger import create_audit_record

def test_audit_hash_is_deterministic():
    payload = {"prompt_id": "GOV-100", "decision": "ALLOW", "violations": []}
    rec1 = create_audit_record(payload)
    rec2 = create_audit_record(payload)
    assert len(rec1["sha256_hash"]) == 64
    assert rec1["sha256_hash"] == rec2["sha256_hash"]

def test_audit_hash_detects_tampering():
    p1 = {"prompt_id": "GOV-100", "decision": "ALLOW", "violations": []}
    p2 = {"prompt_id": "GOV-100", "decision": "BLOCK", "violations": []}
    assert create_audit_record(p1)["sha256_hash"] != create_audit_record(p2)["sha256_hash"]
