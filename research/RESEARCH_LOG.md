# Engineering & Empirical Research Log

## Entry 01 — Deterministic FAR/DFARS Citation & PII Interception
* **Hypothesis:** Pre-submission regex and allowlist validation (`src/deterministic_guardrail.py`) can intercept fabricated federal acquisition clauses and CUI/PII patterns with 100% deterministic recall and negligible latency overhead.
* **Experiment Setup:** Evaluated 5,000 seeded synthetic GovCon RFP payloads (`seed=42`) containing valid clauses, fabricated FAR/DFARS citations, and simulated SSN/CAGE leakage.
* **Observed Results:** Achieved 100.0% classification accuracy across all 5,000 prompts at sub-millisecond per-prompt latency (see `benchmarks/BENCHMARK_REPORT.md`).
* **Conclusion:** Pairing probabilistic LLM drafting with a deterministic compliance gate eliminates unverified citation hallucinations before human review.

## Entry 02 — Tamper-Evident Compliance Audit Logging
* **Hypothesis:** Canonical JSON serialization paired with SHA-256 hashing (`src/audit_logger.py`) satisfies NIST AI RMF `GOVERN-1.2` traceability requirements without external database dependencies.
* **Validation:** Confirmed deterministic hash reproducibility and tamper detection via `tests/test_audit_logger.py` under automated GitHub Actions CI (`GovCon AI Guardrails CI`).
* **Next Iteration (`v0.2.0`):** Integrate full FAR Part 52 clause-matrix lookup and automated SPRS score range verification.
