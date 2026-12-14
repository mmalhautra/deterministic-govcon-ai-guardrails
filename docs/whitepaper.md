# Eliminating LLM Hallucinations in Federal Supply-Chain Compliance via Deterministic AI Guardrails

**Author:** Mahesh Malhautra  
**Repository:** `mmalhautra/deterministic-govcon-ai-guardrails`  
**License:** Apache License 2.0  
**Target Sector:** U.S. Federal Contracting (GovCon) & Defense Industrial Base Supply Chain  

---

## Executive Summary
Small and mid-sized U.S. businesses (SMBs) represent a vital engine of innovation and operational capacity across the U.S. federal and defense supply chain. Yet competing for and executing federal contracts requires navigating complex regulatory frameworks—including the **Federal Acquisition Regulation (FAR)**, **Defense Federal Acquisition Regulation Supplement (DFARS)**, **NIST SP 800-171**, and **Cybersecurity Maturity Model Certification (CMMC 2.0)**.

While Large Language Models (LLMs) offer dramatic productivity gains in parsing lengthy solicitations (SF 1442, SF 30, RFP Sections C/H/L/M) and drafting compliance matrices, **probabilistic generative AI systems are inherently prone to hallucinations, arithmetic errors, and ungrounded regulatory attestations**. In federal procurement, submitting an AI-generated proposal that miscalculates Contract Line Item Numbers (CLINs) or falsely attests to CUI cybersecurity readiness exposes U.S. contractors to bid disqualification, False Claims Act liability, and agency contract performance risk.

This whitepaper presents a **hybrid neuro-symbolic architecture**—pairing probabilistic LLM extraction with a **Deterministic AI Governance Rule-Engine** (`guardrails/compliance_auditor.py`)—that enforces mathematical accuracy, mandatory FAR/DFARS clause verification, and strict source-section citation grounding before any human submission.

---

## 1. The Probabilistic AI Risk Gap in Federal Procurement
Deploying off-the-shelf LLMs directly into GovCon bid and contract workflows introduces four critical failure modes:

1. **Ungrounded Compliance Hallucinations:** LLMs frequently infer or fabricate compliance capabilities (e.g., claiming FedRAMP High or CMMC Level 2 readiness) based on generic training priors rather than explicit evidence in the solicitation text.
2. **CLIN Arithmetic & Ceiling Drift:** Probabilistic token prediction struggles with multi-line pricing schedules, frequently producing unit-price $\times$ quantity sums that conflict with stated total contract ceilings.
3. **Omission of Flow-Down Cybersecurity Clauses:** When a solicitation embeds `DFARS 252.204-7012` (Safeguarding Covered Defense Information) or `FAR 52.204-21`, generic AI summaries often overlook mandatory prerequisites such as an active Supplier Performance Risk System (SPRS) score or SAM.gov entity validation.
4. **Lack of Deterministic Audit Trails:** Federal contracting officers and prime contractors require deterministic, reproducible audit logs explaining *why* a compliance check passed or failed—something opaque neural weights cannot provide alone.

---

## 2. Reference Architecture: Hybrid Probabilistic-Deterministic Pipeline

To capture the speed of generative AI without sacrificing regulatory precision, the architecture separates **information extraction** from **compliance verification**:

### Layer 1: Probabilistic LLM Extraction Layer
* An LLM ingests unstructured federal solicitation documents (PDF/DOCX) and outputs a structured JSON candidate payload containing extracted CLIN tables, detected FAR/DFARS clauses, entity registration metadata, and proposed compliance attestations.
* **Strict Prompt Constraint:** Every extracted compliance claim must include a `source_section` pointer mapping back to the exact solicitation clause (e.g., `Section C.4.2`).

### Layer 2: Deterministic AI Governance Engine (Zero-Hallucination Gate)
The structured JSON payload is passed to a deterministic, rule-based validator (`guardrails/compliance_auditor.py`) that executes four non-probabilistic verification gates:
1. **RULE-01 — Citation Grounding Gate:** Inspects every AI attestation dictionary. If any claim lacks a non-empty `source_section` reference, the engine flags an ungrounded hallucination and blocks progression.
2. **RULE-02 — Deterministic CLIN Arithmetic Reconciliation:** Computes $\sum (\text{quantity}_i \times \text{unit\_price}_i)$ using exact decimal rounding and compares the result against `stated_total_amount`. Any variance exceeding $\$0.01$ triggers an immediate arithmetic failure.
3. **RULE-03 — Mandatory Cybersecurity Clause & SPRS Gate:** Cross-references `detected_clauses` against statutory triggers. If `DFARS 252.204-7012` is present, the engine enforces the presence of a valid integer `nist_800_171_sprs_score`.
4. **RULE-04 — Entity Eligibility Gate:** Verifies that `sam_registration_status` equals `ACTIVE` prior to bid assembly.

### Layer 3: Human-in-the-Loop Remediation & Audit Logging
* **Blocked Payloads (`[BLOCKED]`):** Specific rule failures are surfaced to the capture/compliance manager with exact remediation guidance (e.g., reconciling CLIN 0001/0002 totals or updating SPRS documentation).
* **Approved Payloads (`[APPROVED]`):** Only payloads passing 100% of deterministic gates advance to final proposal packaging, accompanied by a timestamped audit log aligned with the **NIST AI Risk Management Framework (AI RMF)** (`Govern`, `Map`, `Measure`, `Manage`).

---

## 3. Alignment with NIST AI RMF & Federal Modernization Goals
| NIST AI RMF Function | Architectural Implementation |
| :--- | :--- |
| **GOVERN** | Enforces non-negotiable FAR/DFARS and NIST SP 800-171 policy rules outside the LLM's probabilistic weights. |
| **MAP** | Links every AI-extracted obligation directly to solicitation sections (`SF 1442`, `Section C`, `Section H`) and statutory clauses. |
| **MEASURE** | Quantifies extraction accuracy via deterministic pass/fail rule telemetry (`Rules Evaluated` vs. `Rules Passed`). |
| **MANAGE** | Blocks non-compliant or hallucinated outputs automatically before external submission to federal agencies. |

---

## 4. Strengthening U.S. Small Business Participation
Tier-1 defense primes employ large legal and compliance departments to review federal solicitations. By open-sourcing this deterministic guardrail framework under the **Apache License 2.0**, U.S. small businesses, veteran-owned firms, and regional technology providers gain access to enterprise-grade AI compliance verification—lowering bid preparation costs, reducing compliance errors, and strengthening the broader U.S. federal industrial base.

---

## 5. Citation & Open-Source Governance
To reference this architecture in technical documentation or compliance audits:
> Malhautra, M. (2026). *Eliminating LLM Hallucinations in Federal Supply-Chain Compliance via Deterministic AI Guardrails* (v1.0). GitHub: `https://github.com`
