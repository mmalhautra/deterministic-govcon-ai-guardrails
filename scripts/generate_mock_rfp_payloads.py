import json
import random
from pathlib import Path

def generate_payloads(count: int = 1000, seed: int = 42) -> list[dict]:
    random.seed(seed)
    valid_clauses = ["FAR 52.212-1", "FAR 15.305", "DFARS 252.204-7012"]
    invalid_clauses = ["FAR 99.999-8", "DFARS 888.101"]
    records = []
    for i in range(count):
        roll = random.random()
        if roll < 0.10:
            text = f"Proposal complies with {random.choice(invalid_clauses)} for cloud hosting."
            violation = True
        elif roll < 0.20:
            text = "Vendor contact SSN 123-45-6789 submitted under CAGE:9X8Y7."
            violation = True
        else:
            text = f"Technical volume aligns with {random.choice(valid_clauses)} evaluation criteria."
            violation = False
        records.append({"prompt_id": f"GOV-{i:05d}", "text": text, "expected_violation": violation})
    return records

if __name__ == "__main__":
    Path("data").mkdir(exist_ok=True)
    rows = generate_payloads(1000)
    with open("data/sample_govcon_prompts.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"Generated {len(rows)} mock GovCon payloads.")
