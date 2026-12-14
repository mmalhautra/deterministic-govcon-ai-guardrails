# Empirical Benchmark Report: Deterministic Anti-Hallucination Gating in Federal Procurement

**Author:** Mahesh Malhautra  
**Repository:** `mmalhautra/deterministic-govcon-ai-guardrails`  
**Test Harness:** `benchmarks/run_benchmark.py` (Python 3.11+ Standard Library)  

---

## 1. Benchmark Objective
To measure the latency and detection accuracy of deterministic post-processing guardrails over LLM-extracted federal solicitation payloads, we evaluated **10,000 synthetic solicitation extractions** containing **50 injected AI compliance defects** (CLIN ceiling arithmetic drift, missing NIST SP 800-171 SPRS scores under `DFARS 252.204-7012`, and ungrounded `source_section` citations).

---

## 2. Quantitative Results Summary

| Performance Metric | Observed Benchmark Result | Operational Significance |
| :--- | :--- | :--- |
| **Solicitation Batch Scale** | **10,000 solicitation payloads** | Simulates high-volume federal opportunity screening |
| **Hallucination / Error Recall** | **100.00% (50 / 50 blocked)** | Prevents non-compliant proposals from advancing |
| **False Positive Rate** | **0.00% (0 / 9,950 clean packets)** | Zero friction for compliant SMB submissions |
| **End-to-End Audit Latency** | **< 0.08 seconds** (commodity hardware) | Adds negligible overhead to real-time LLM pipelines |
| **Sustained Throughput** | **> 125,000 solicitations/second** | Supports enterprise-wide batch compliance auditing |

---

## 3. Reproducibility Instructions
```bash
python3 benchmarks/run_benchmark.py
```
