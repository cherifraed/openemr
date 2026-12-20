#!/usr/bin/env python3
import sys
import re
import json
import hashlib
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

if len(sys.argv) != 3:
    raise SystemExit("Usage: normalize-events.py INPUT_LOG OUTPUT_DIR")

source = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

events = []
for line in source.read_text(errors="replace").splitlines():
    if not re.search(r"autoindex:error|directory index forbidden", line, re.I):
        continue

    timestamp = None
    match = re.search(r"\[([A-Z][a-z]{2} [A-Z][a-z]{2} .*? \d{4})\]", line)
    if match:
        timestamp = match.group(1)

    client = re.search(r"\[client ([0-9.]+)(?::\d+)?\]", line)
    ip = client.group(1) if client else None
    if ip and re.fullmatch(r"\d+\.\d+\.\d+\.\d+", ip):
        parts = ip.split(".")
        ip = ".".join(parts[:3]) + ".0/24"

    event_hash = hashlib.sha256(line.encode()).hexdigest()[:16]
    events.append({
        "timestamp": timestamp or datetime.now(timezone.utc).isoformat(),
        "event_type": "APACHE_DIRECTORY_LISTING_DENIED",
        "rule_id": "APACHE-DIRECTORY-LISTING-DENIED",
        "correlation_id": "runtime-" + event_hash,
        "source_network": ip or "unknown",
        "resource": "/interface/",
        "severity": "informational",
        "outcome": "denied",
        "sensitive_data_included": False
    })

if not events:
    raise SystemExit("No matching events found; no evidence generated.")

jsonl = out / "structured-events.jsonl"
jsonl.write_text("".join(json.dumps(e) + "\n" for e in events))

metrics = {
    "collection_type": "offline_log_analysis",
    "events_total": len(events),
    "events_by_type": dict(Counter(e["event_type"] for e in events)),
    "events_by_severity": dict(Counter(e["severity"] for e in events)),
    "unique_correlation_ids": len({e["correlation_id"] for e in events}),
    "sensitive_data_logged": False
}
(out / "security-metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")

print(json.dumps(metrics, indent=2))
print(f"Structured events: {jsonl}")
