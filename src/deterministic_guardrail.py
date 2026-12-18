import re
import time
from pathlib import Path
import yaml

class DeterministicGuardrail:
    def __init__(self, policy_path: str = "schemas/govcon_policy_violations.yaml"):
        self.policy = yaml.safe_load(Path(policy_path).read_text())

    def validate(self, payload: dict) -> dict:
        start = time.perf_counter()
        text = payload.get("text", "")
        violations = []

        for rule in self.policy["policies"]:
            if rule["code"] == "UNVERIFIED_FAR_CITATION":
                citations = re.findall(r"\b(?:FAR|DFARS)\s+\d+\.\d+(?:-\d+)?\b", text)
                for c in citations:
                    if not any(c.startswith(prefix) for prefix in rule["allowed_prefixes"]):
                        violations.append({"rule_id": rule["rule_id"], "detail": f"Unverified citation: {c}"})
            elif rule["code"] == "PII_CUI_LEAKAGE":
                for pat in rule["patterns"]:
                    if re.search(pat, text):
                        violations.append({"rule_id": rule["rule_id"], "detail": "Sensitive PII/CAGE pattern detected"})

        elapsed_ms = (time.perf_counter() - start) * 1000
        return {
            "prompt_id": payload.get("prompt_id"),
            "decision": "BLOCK" if violations else "ALLOW",
            "violations": violations,
            "latency_ms": round(elapsed_ms, 4)
        }
