import hashlib
import json
from datetime import datetime, timezone

def create_audit_record(decision_payload: dict) -> dict:
    canonical = json.dumps(decision_payload, sort_keys=True)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "prompt_id": decision_payload.get("prompt_id"),
        "decision": decision_payload.get("decision"),
        "sha256_hash": digest
    }
