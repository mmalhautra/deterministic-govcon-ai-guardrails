#!/usr/bin/env python3
"""
Empirical Performance & Hallucination-Detection Benchmark for GovCon AI Guardrails.
Evaluates 10,000 synthetic LLM-extracted federal solicitation payloads containing
injected CLIN arithmetic errors, missing SPRS scores, and ungrounded citations.
"""

import sys
import time
from pathlib import Path


def generate_synthetic_solicitations(total_docs: int = 10000, injected_flaws: int = 50) -> list:
    docs = []
    for i in range(total_docs):
        is_flawed = i < injected_flaws
        flaw_type = i % 3

        clins = [
            {"clin_number": "0001", "quantity": 2, "unit_price": 125000.00},
            {"clin_number": "0002", "quantity": 1, "unit_price": 250000.00},
        ]
        stated_total = 515000.00 if (is_flawed and flaw_type == 0) else 500000.00
        sprs_score = None if (is_flawed and flaw_type == 1) else 105
        source_sec = "" if (is_flawed and flaw_type == 2) else "Section C.4.1"

        docs.append({
            "solicitation_id": f"W912DY-26-R-{10000 + i}",
            "sam_registration_status": "ACTIVE",
            "nist_800_171_sprs_score": sprs_score,
            "detected_clauses": ["FAR 52.204-21", "DFARS 252.204-7012"],
            "clins": clins,
            "stated_total_amount": stated_total,
            "ai_attestations": {
                "cmmc_level_2": {
                    "value": "CUI enclave verified",
                    "source_section": source_sec,
                }
            },
        })
    return docs


def evaluate_payload(payload: dict) -> bool:
    # Returns True if violation detected
    for v in payload.get("ai_attestations", {}).values():
        if not v.get("source_section"):
            return True

    computed = sum(round(c["quantity"] * c["unit_price"], 2) for c in payload.get("clins", []))
    if abs(computed - round(float(payload.get("stated_total_amount", 0.0)), 2)) > 0.01:
        return True

    if "DFARS 252.204-7012" in payload.get("detected_clauses", []):
        if not isinstance(payload.get("nist_800_171_sprs_score"), int):
            return True

    if payload.get("sam_registration_status") != "ACTIVE":
        return True

    return False


def execute_benchmark(total_docs: int = 10000, injected_flaws: int = 50) -> None:
    dataset = generate_synthetic_solicitations(total_docs, injected_flaws)

    start_time = time.perf_counter()
    blocked_count = sum(1 for doc in dataset if evaluate_payload(doc))
    elapsed = time.perf_counter() - start_time

    throughput = total_docs / elapsed if elapsed > 0 else 0.0
    recall = (blocked_count / injected_flaws * 100.0) if injected_flaws else 100.0

    print("=" * 72)
    print("GOVCON AI COMPLIANCE GUARDRAILS — EMPIRICAL PERFORMANCE BENCHMARK")
    print("=" * 72)
    print(f"Solicitations Audited    : {total_docs:,}")
    print(f"Injected AI Violations   : {injected_flaws}")
    print(f"Violations Blocked       : {blocked_count} ({recall:.2f}% Recall)")
    print(f"Total Execution Time     : {elapsed:.4f} seconds")
    print(f"Audit Throughput         : {throughput:,.0f} solicitations/second")
    print("=" * 72)


if __name__ == "__main__":
    execute_benchmark(10000, 50)
