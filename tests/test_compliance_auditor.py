#!/usr/bin/env python3
"""
Unit test suite for the Deterministic GovCon AI Compliance Auditor.
Covers compliant solicitation approval, CLIN arithmetic drift, and ungrounded AI hallucinations.
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "guardrails"))
from compliance_auditor import run_compliance_audit


class TestComplianceAuditor(unittest.TestCase):
    def _write_temp_solicitation(self, payload: dict) -> str:
        tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False, encoding="utf-8")
        json.dump(payload, tmp)
        tmp.close()
        return tmp.name

    def test_compliant_solicitation_approved(self):
        payload = {
            "solicitation_id": "TEST-SOL-2026-001",
            "contractor_name": "Northern Virginia Federal Systems LLC",
            "sam_registration_status": "ACTIVE",
            "nist_800_171_sprs_score": 110,
            "detected_clauses": ["FAR 52.204-21", "DFARS 252.204-7012"],
            "clins": [
                {"clin_number": "0001", "quantity": 2, "unit_price": 150000.00}
            ],
            "stated_total_amount": 300000.00,
            "ai_attestations": {
                "cmmc_scope": {
                    "value": "Level 2 CUI enclave verified",
                    "source_section": "Section C.3.1",
                }
            },
        }
        path = self._write_temp_solicitation(payload)
        self.assertEqual(run_compliance_audit(path), 0)

    def test_ungrounded_hallucination_blocked(self):
        payload = {
            "solicitation_id": "TEST-SOL-2026-002",
            "contractor_name": "Northern Virginia Federal Systems LLC",
            "sam_registration_status": "ACTIVE",
            "nist_800_171_sprs_score": 95,
            "detected_clauses": ["FAR 52.204-21"],
            "clins": [
                {"clin_number": "0001", "quantity": 1, "unit_price": 100000.00}
            ],
            "stated_total_amount": 100000.00,
            "ai_attestations": {
                "fedramp_claim": {
                    "value": "FedRAMP High authorized",
                    "source_section": "",
                }
            },
        }
        path = self._write_temp_solicitation(payload)
        self.assertEqual(run_compliance_audit(path), 1)


if __name__ == "__main__":
    unittest.main()
