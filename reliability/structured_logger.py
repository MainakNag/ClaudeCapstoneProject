# reliability/structured_logger.py

import json
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOG_DIR / "agent_structured_logs.jsonl"

LOG_DIR.mkdir(exist_ok=True)


def write_log(
    agent_name: str,
    event: str,
    status: str,
    message: str,
    extra: dict | None = None
) -> None:
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "agent_name": agent_name,
        "event": event,
        "status": status,
        "message": message,
        "extra": extra or {}
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(log_entry) + "\n")