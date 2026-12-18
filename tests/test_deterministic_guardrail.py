from src.deterministic_guardrail import DeterministicGuardrail

def test_valid_far_citation_allowed():
    guard = DeterministicGuardrail()
    payload = {
        "prompt_id": "GOV-001",
        "text": "Proposal complies with FAR 52.212-1 requirements."
    }
    res = guard.validate(payload)
    assert res["decision"] == "ALLOW"
    assert res["violations"] == []

def test_fabricated_far_citation_blocked():
    guard = DeterministicGuardrail()
    payload = {
        "prompt_id": "GOV-002",
        "text": "Proposal complies with FAR 99.999-8 requirements."
    }
    res = guard.validate(payload)
    assert res["decision"] == "BLOCK"
    assert res["violations"][0]["rule_id"] == "RULE-GOV-001"

def test_ssn_leakage_blocked():
    guard = DeterministicGuardrail()
    payload = {
        "prompt_id": "GOV-003",
        "text": "Applicant SSN is 123-45-6789."
    }
    res = guard.validate(payload)
    assert res["decision"] == "BLOCK"
    assert res["violations"][0]["rule_id"] == "RULE-GOV-002"

def test_empty_text_handled_safely():
    guard = DeterministicGuardrail()
    res = guard.validate({"prompt_id": "GOV-004", "text": ""})
    assert res["decision"] == "ALLOW"
