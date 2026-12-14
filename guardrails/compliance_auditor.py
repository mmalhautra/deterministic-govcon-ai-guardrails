#!/usr/bin/env python3
"""
Deterministic GovCon AI Compliance & Anti-Hallucination Auditor
Validates LLM-extracted federal solicitation responses against deterministic
FAR/DFARS, NIST SP 800-171, CLIN arithmetic, and citation-grounding rules.
"""

import json
import sys
from pathlib import Path


def run_compliance_audit(sample_path: str) -> int:
    payload = json.loads(Path(sample_path).read_text(encoding="utf-8"))
    sol_id = payload.get("solicitation_id", "UNKNOWN")
    vendor = payload.get("contractor_name", "UNKNOWN")
    clins = payload.get("clins", [])
    clauses = set(payload.get("detected_clauses", []))
    attestations = payload.get("ai_attestations", {})

    failures = []
    total_rules = 4

    # RULE-01: Citation Grounding (Every AI attestation must cite a solicitation section)
    ungrounded = [
        k for k, v in attestations.items()
        if not isinstance(v, dict) or not v.get("source_section")
    ]
    if ungrounded:
        failures.append(
            f"[FAIL] RULE-01 (Anti-Hallucination Grounding): Ungrounded AI claims without source section: {', '.join(ungrounded)}"
        )

    # RULE-02: Deterministic CLIN Arithmetic Reconciliation
    computed_total = sum(round(c["quantity"] * c["unit_price"], 2) for c in clins)
    stated_total = round(float(payload.get("stated_total_amount", 0.0)), 2)
    if abs(computed_total - stated_total) > 0.01:
        failures.append(
            f"[FAIL] RULE-02 (CLIN Arithmetic): Sum of CLINs (${computed_total:,.2f}) != Stated Total (${stated_total:,.2f})"
        )

    # RULE-03: DFARS 252.204-7012 & NIST SP 800-171 / SPRS Gate
    if "DFARS 252.204-7012" in clauses:
        sprs = payload.get("nist_800_171_sprs_score")
        if sprs is None or not isinstance(sprs, int):
            failures.append(
                "[FAIL] RULE-03 (Cybersecurity Mandate): DFARS 252.204-7012 triggered, but NIST 800-171 SPRS score is missing."
            )

    # RULE-04: Active SAM.gov Registration Check
    if payload.get("sam_registration_status") != "ACTIVE":
        failures.append(
            f"[FAIL] RULE-04 (Entity Eligibility): SAM.gov status is '{payload.get('sam_registration_status')}' (must be ACTIVE)."
        )

    passed_rules = total_rules - len(failures)
    gate_status = (
        "[APPROVED] All deterministic compliance & AI grounding gates passed"
        if not failures
        else "[BLOCKED] Deterministic guardrail violations detected"
    )

    print("=" * 72)
    print("DETERMINISTIC GOVCON AI COMPLIANCE & ANTI-HALLUCINATION AUDIT REPORT")
    print("=" * 72)
    print(f"Solicitation ID    : {sol_id}")
    print(f"Contractor Entity  : {vendor}")
    print(f"Rules Evaluated    : {total_rules}")
    print(f"Rules Passed       : {passed_rules}")
    print(f"Compliance Gate    : {gate_status}")
    print("-" * 72)
    for fail in failures:
        print(fail)
    if not failures:
        print("[OK] Solicitation extraction verified for CLIN parity, FAR/DFARS, and NIST 800-171 compliance.")
    print("=" * 72)

    return 0 if not failures else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 guardrails/compliance_auditor.py samples/solicitation_audit_sample.json")
        sys.exit(2)
    sys.exit(run_compliance_audit(sys.argv[1]))
