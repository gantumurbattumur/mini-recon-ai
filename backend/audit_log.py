import json
from datetime import datetime

LOG_FILE = "data/audit_log.jsonl"

def log_action(action_type, payload):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "action_type": action_type,
        "payload": payload
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

    return entry
