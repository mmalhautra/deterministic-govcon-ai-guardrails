# NIST AI RMF & FedRAMP Deterministic Guardrail Matrix

| Rule ID | Framework Reference | Control Objective | Inspection Target | Deterministic Enforcement |
| :--- | :--- | :--- | :--- | :--- |
| `RULE-GOV-001` | NIST AI RMF MEASURE 2.6 | Prevent fabricated regulatory citations | Output text (`FAR` / `DFARS` regex) | Block response if clause ID not in allowlist |
| `RULE-GOV-002` | NIST SP 800-53 SI-12 | Prevent CUI / PII data exfiltration | Prompt & completion payloads | Redact SSN, CAGE, DUNS, or email patterns |
| `RULE-GOV-003` | NIST AI RMF GOVERN 1.2 | Immutable compliance audit trail | Every inference transaction | Emit SHA-256 hashed JSON audit log |
| `RULE-GOV-004` | FedRAMP High AC-3 | Enforce role-based acquisition boundary | Request metadata (`clearance_tier`) | Reject cross-agency solicitation queries |
