# Federal Procurement & AI Governance Regulatory Mapping Matrix

**Author:** Mahesh Malhautra  
**Repository:** `mmalhautra/deterministic-govcon-ai-guardrails`  
**Scope:** Mapping FAR/DFARS, NIST SP 800-171, CMMC 2.0, and NIST AI RMF Controls to Deterministic Guardrail Rules  

---

## 1. Research Overview
When small and mid-sized U.S. businesses (SMBs) use generative AI to analyze federal solicitations (`SF 1442`, `SF 30`, `RFP Sections C/H/L/M`) and prepare proposals, probabilistic language models frequently generate plausible-sounding but legally non-compliant outputs. In federal acquisition, submitting inaccurate pricing schedules or unverified cybersecurity attestations carries severe legal and financial consequences.

This research matrix maps statutory federal acquisition clauses and NIST governance standards directly to the deterministic verification gates implemented in `guardrails/compliance_auditor.py`.

---

## 2. Federal Regulatory & AI Governance Control Matrix

| Regulatory Clause / Standard | Statutory Requirement | Generative AI Failure Mode | Deterministic Guardrail Implementation |
| :--- | :--- | :--- | :--- |
| **DFARS 252.204-7012 (Safeguarding Covered Defense Information)** | Requires DoD contractors handling Controlled Unclassified Information (CUI) to implement NIST SP 800-171 controls and maintain a current SPRS assessment score. | LLM summarizes technical scope but overlooks `DFARS 252.204-7012` flow-down triggers or omits SPRS score verification. | `RULE-03 (Cybersecurity Mandate)`: Programmatically detects `DFARS 252.204-7012` and blocks submission if `nist_800_171_sprs_score` is missing or non-integer. |
| **FAR 52.204-21 (Basic Safeguarding of Covered Contractor Information Systems)** | Mandates 15 baseline cybersecurity safeguarding controls for federal contractors handling Federal Contract Information (FCI). | AI-generated compliance matrices assert blanket compliance without mapping back to specific solicitation sections. | `RULE-01 (Anti-Hallucination Grounding)`: Rejects any AI attestation lacking an explicit, non-empty `source_section` citation. |
| **CMMC 2.0 (32 CFR Part 170 — Cybersecurity Maturity Model Certification)** | Enforces third-party or self-assessment certification levels (Levels 1–3) prior to DoD contract award. | Probabilistic models conflate CMMC Level 1 self-assessment rules with Level 2 CUI enclave mandates. | Explicit clause-to-evidence schema validation requiring documented enclave scope (`ai_attestations`) grounded in Section C/H clauses. |
| **FAR Part 15 & SF 1442 (Contract Line Item Number / CLIN Pricing Integrity)** | Requires exact mathematical consistency across unit prices, quantities, extended totals, and overall contract ceiling. | Token-based LLM arithmetic introduces subtle rounding or summation discrepancies across multi-CLIN schedules. | `RULE-02 (CLIN Arithmetic Reconciliation)`: Deterministic floating-point summation ($\sum q_i \times p_i$) enforcing exact parity ($\le \$0.01$ tolerance) with `stated_total_amount`. |
| **FAR Subpart 9.1 / SAM.gov Registration (FAR 52.204-7)** | Contractor must hold an active System for Award Management (`SAM.gov`) registration at time of offer submission. | Automated bid pipelines advance expired or pending entities into final proposal packaging. | `RULE-04 (Entity Eligibility Gate)`: Hard-blocks any solicitation packet where `sam_registration_status != "ACTIVE"`. |
| **NIST AI Risk Management Framework (AI RMF 1.0 — Govern, Map, Measure, Manage)** | Requires transparent, reproducible, and accountable controls to mitigate generative AI hallucinations in high-stakes decisions. | Opaque neural weights provide no deterministic audit trail explaining why a compliance check passed or failed. | Hybrid neuro-symbolic architecture separating LLM extraction from deterministic Python rule evaluation with auditable pass/fail logs. |

---

## 3. Research Methodology & Industry Alignment
1. **GovCon Workflow Analysis:** Informed by architectural strategy and partner ecosystem design for unified GovCon platforms serving 500+ U.S. government contractors (`1ramp.ai`), addressing the exact friction points SMBs face in opportunity matching, solicitation parsing, and compliance readiness.
2. **Neuro-Symbolic Verification Design:** By restricting LLMs to structured JSON extraction and delegating arithmetic, clause-triggering, and citation checks to deterministic code, the system eliminates stochastic compliance failures.

---

## 4. References & Standards Consulted
* U.S. Department of Defense (DoD), *Defense Federal Acquisition Regulation Supplement (DFARS) 252.204-7012 & 252.204-7019/7020*.
* General Services Administration (GSA), *Federal Acquisition Regulation (FAR) Part 15 & Subpart 52.204*.
* National Institute of Standards and Technology (NIST), *SP 800-171 Rev. 3 (Protecting Controlled Unclassified Information)* & *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*.
