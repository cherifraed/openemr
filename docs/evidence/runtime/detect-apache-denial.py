#!/usr/bin/env python3
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    print(f"Usage: {sys.argv[0]} <log-file>", file=sys.stderr)
    sys.exit(2)

path = Path(sys.argv[1])
if not path.is_file():
    print(f"Log file not found: {path}", file=sys.stderr)
    sys.exit(2)

pattern = re.compile(
    r'autoindex:error|directory index forbidden',
    re.IGNORECASE
)

matches = [
    line.strip()
    for line in path.read_text(errors="replace").splitlines()
    if pattern.search(line)
]

print("MediTrack runtime security detection")
print("Rule: APACHE-DIRECTORY-LISTING-DENIED")
print(f"Events detected: {len(matches)}")
print("Classification: Security control denial")
print("Severity: Informational")
print("Interpretation: Apache prevented directory listing.")
print("Attack confirmed: No")

for event in matches:
    print(f"EVENT: {event}")

sys.exit(0 if matches else 1)
