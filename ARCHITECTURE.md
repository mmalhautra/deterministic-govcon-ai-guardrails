# System Architecture: Deterministic GovCon AI Guardrails

## 1. Deterministic Pre-Submission Verification Gate
Probabilistic LLM outputs are intercepted and validated against strict, deterministic federal compliance policies (FAR/DFARS, NIST SP 800-171, NIST AI RMF) before reaching human reviewers or submission portals.

```mermaid
flowchart TD
    A[LLM-Generated Solicitation /<br/>RFP Draft Payload] --> B[DeterministicGuardrail Engine<br/>src/deterministic_guardrail.py]
    C[Policy Violation Schema<br/>schemas/govcon_policy_violations.yaml] --> B
    B -->|Decision: ALLOW| D[Audit-Ready GovCon Artifact]
    B -->|Decision: BLOCK<br/>RULE-GOV-001 / RULE-GOV-002| E[Hallucination & PII Quarantine]
    E --> F[Flag Unverified FAR/DFARS Citations<br/>or Block CUI/PII Exfiltration]
    D --> G[Compliance Auditor CLI<br/>guardrails/compliance_auditor.py]
```

## 2. Hallucination & PII Interception Sequence
```mermaid
sequenceDiagram
    participant LLM as Probabilistic LLM Layer
    participant Guard as DeterministicGuardrail
    participant Policy as govcon_policy_violations.yaml
    participant User as GovCon Compliance Reviewer

    LLM->>Guard: Submit draft text (prompt_id, text)
    Guard->>Policy: Check FAR/DFARS allowlist & PII/CAGE regex
    alt Violation Detected (Fabricated Clause or SSN/CAGE)
        Guard-->>User: BLOCK (Rule ID + Violation Detail)
    else Zero Violations
        Guard-->>User: ALLOW (Cleared for human review)
    end
```
