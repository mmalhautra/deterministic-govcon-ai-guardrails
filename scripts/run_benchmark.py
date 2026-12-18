import statistics
import time
from pathlib import Path
from scripts.generate_mock_rfp_payloads import generate_payloads
from src.deterministic_guardrail import DeterministicGuardrail

def main():
    payloads = generate_payloads(count=5000, seed=42)
    guard = DeterministicGuardrail()
    latencies = []
    correct = 0

    t0 = time.perf_counter()
    for p in payloads:
        res = guard.validate(p)
        latencies.append(res["latency_ms"])
        predicted = res["decision"] == "BLOCK"
        if predicted == p["expected_violation"]:
            correct += 1
    total_sec = time.perf_counter() - t0

    latencies.sort()
    p50 = statistics.median(latencies)
    p95 = latencies[int(len(latencies) * 0.95)]
    p99 = latencies[int(len(latencies) * 0.99)]
    throughput = round(len(payloads) / total_sec, 1)
    accuracy = round((correct / len(payloads)) * 100, 2)

    report = f"""# Empirical Benchmark Report (5,000 GovCon Prompts)

| Metric | Measured Value |
| :--- | :--- |
| Total Prompts Evaluated | {len(payloads)} |
| Classification Accuracy | {accuracy}% |
| Throughput | {throughput} prompts/sec |
| p50 Latency | {p50:.4f} ms |
| p95 Latency | {p95:.4f} ms |
| p99 Latency | {p99:.4f} ms |
"""
    Path("benchmarks").mkdir(exist_ok=True)
    Path("benchmarks/BENCHMARK_REPORT.md").write_text(report)
    print(report)

if __name__ == "__main__":
    main()
