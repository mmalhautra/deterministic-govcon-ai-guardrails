[![GovCon AI Guardrails CI](https://github.com/mmalhautra/deterministic-govcon-ai-guardrails/actions/workflows/ci-audit.yml/badge.svg)](https://github.com/mmalhautra/deterministic-govcon-ai-guardrails/actions/workflows/ci-audit.yml)

# Deterministic AI Guardrails for Federal Supply-Chain & GovCon Compliance

[![License](https://shields.io)](https://opensource.org)
[![Domain](https://shields.io)]()
[![Release](https://shields.io)]()
[![CI Verification](https://github.com/mmalhautra/deterministic-govcon-ai-guardrails/actions/workflows/ci-audit.yml/badge.svg)]()


## 1. Problem Statement & National Importance
Small and mid-sized U.S. businesses (SMBs) form the backbone of the federal and defense industrial supply chain, yet they face high compliance barriers when bidding on and executing government contracts under **FAR/DFARS, NIST SP 800-171, and CMMC 2.0**. While generative AI (LLMs) can accelerate solicitation analysis and proposal drafting, **probabilistic LLM outputs frequently introduce hallucinated compliance claims, misread Contract Line Item Numbers (CLINs), and omit mandatory cybersecurity clauses**—exposing U.S. contractors and agencies to audit failures and contract defaults.

This open-source repository provides a **vendor-agnostic, deterministic AI governance architecture** and a zero-dependency **Compliance Rule-Engine CLI** that validates AI-extracted solicitation artifacts against strict deterministic rules before human submission.

---

## 2. Reference Architecture: Deterministic Verification Gate

```text
+-----------------------------------------------------------------------------------+
|                   FEDERAL SOLICITATION & CONTRACT ARTIFACTS                       |
|      [SF 1442 / SF 30 Forms]       [CLIN Schedules]       [FAR / DFARS Clauses]   |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
                  +-----------------------------------------------+
                  |     PROBABILISTIC LLM EXTRACTION LAYER        |
                  |  (Structured JSON Draft: Scope, Pricing,      |
                  |   NIST 800-171 / CMMC Attestations)           |
                  +-----------------------+-----------------------+
                                          |
                                          v
                  +-----------------------------------------------+
                  |    DETERMINISTIC AI GOVERNANCE ENGINE         |
                  |  1. CLIN Arithmetic & Ceiling Reconciliation  |
                  |  2. Mandatory FAR/DFARS Clause Presence Gate  |
                  |  3. NIST 800-171 / CMMC Evidence Verification |
                  |  4. Anti-Hallucination Citation Grounding     |
                  +-----------------------+-----------------------+
                                          |
                          +---------------+---------------+
                          |                               |
                          v                               v
            [PASS: Audit-Ready Packet]      [BLOCKED: Hallucination / Gap]
            [Cryptographic Audit Log]       [Flagged for Compliance Review]
```

---

## 3. Repository Structure
* `README.md` — Architecture blueprint, anti-hallucination control gates, and regulatory mapping.
* `guardrails/compliance_auditor.py` — Zero-dependency Python CLI validator that audits AI-generated solicitation extractions for arithmetic drift, missing FAR/DFARS cybersecurity clauses, and ungrounded compliance claims.
* `samples/solicitation_audit_sample.json` — Synthetic federal solicitation extraction payload demonstrating deterministic pass/fail gating.

---

## 4. Quickstart: Running the Deterministic Compliance Auditor
Requires **Python 3.8+** (uses Python standard library only—no external dependencies).

```bash
# Clone the repository
git clone https://github.com/mmalhautra/deterministic-govcon-ai-guardrails.git
cd deterministic-govcon-ai-guardrails

# Run the deterministic compliance audit
python3 guardrails/compliance_auditor.py samples/solicitation_audit_sample.json
```

### Sample Audit Output
```text
========================================================================
DETERMINISTIC GOVCON AI COMPLIANCE & ANTI-HALLUCINATION AUDIT REPORT
========================================================================
Solicitation ID    : W912DY-26-R-0042 (Synthetic)
Contractor Entity  : Potomac Cloud & Telecom Solutions LLC
Rules Evaluated    : 4
Rules Passed       : 2
Compliance Gate    : [BLOCKED] Deterministic guardrail violations detected
------------------------------------------------------------------------
[FAIL] RULE-02 (CLIN Arithmetic): Sum of CLINs (\$485,000.00) != Stated Total (\$500,000.00)
[FAIL] RULE-03 (Cybersecurity Mandate): DFARS 252.204-7012 triggered, but NIST 800-171 SPRS score is missing.
========================================================================
```

---

## 5. Federal Regulatory Mapping
| Governance Control | Regulatory Standard | Deterministic Guardrail |
| :--- | :--- | :--- |
| **Cybersecurity Readiness** | DFARS 252.204-7012 / NIST SP 800-171 | Blocks proposal attestation if CUI handling is required without an active SPRS score |
| **Supply-Chain Integrity** | FAR 52.204-21 / CMMC 2.0 | Enforces explicit verification of Basic Safeguarding controls prior to submission |
| **Pricing & CLIN Accuracy** | FAR Part 15 / SF 1442 | Deterministic floating-point reconciliation of unit prices, quantities, and total ceiling |
| **AI Hallucination Prevention** | NIST AI RMF (Govern / Measure) | Rejects AI-generated compliance claims lacking explicit source section citations |

---

## 6. Author & Governance Notice
Architected and maintained as an independent, open-source contribution to U.S. federal supply-chain resilience and trustworthy AI governance. All solicitation numbers, vendor names, and datasets in this repository are 100% synthetic.

---

## Independent Verification & Reproducibility (Quickstart)
Run the automated unit test suite and the 5,000-prompt empirical benchmark locally in 3 steps:

```bash
git clone https://github.com/mmalhautra/deterministic-govcon-ai-guardrails.git && cd deterministic-govcon-ai-guardrails
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
PYTHONPATH=. pytest -v && PYTHONPATH=. python3 scripts/run_benchmark.py
```

## Key Research & Architecture Artifacts
* [NIST AI RMF & FedRAMP Standards Matrix](research/NIST_FEDRAMP_MATRIX.md)
* [System & Sequence Architecture (Mermaid)](ARCHITECTURE.md)
* [5,000-Prompt Empirical Benchmark Report](benchmarks/BENCHMARK_REPORT.md)
* [Engineering & Empirical Research Log](research/RESEARCH_LOG.md)
