#!/usr/bin/env python3
"""Load the IG examples (and the Questionnaire) into a FHIR server, e.g. Firely Server, as one transaction.

Every entry is a PUT on [type]/[id], so ids and the references between the examples are kept,
and running it again just updates the same resources.

Profiles, ValueSets, CodeSystems and CapabilityStatements are not included: when the server
validates incoming resources, load those into its administration endpoint first.

Usage:
  python scripts/load_server.py                          # print the transaction Bundle
  python scripts/load_server.py http://localhost:4080    # POST it to the server
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

INPUT = Path(__file__).resolve().parent.parent / "input"

files = sorted((INPUT / "examples").glob("*.json")) + sorted((INPUT / "resources").glob("Questionnaire-*.json"))
entries = []
for path in files:
    res = json.loads(path.read_text(encoding="utf-8"))
    entries.append({"resource": res, "request": {"method": "PUT", "url": f"{res['resourceType']}/{res['id']}"}})
bundle = json.dumps({"resourceType": "Bundle", "type": "transaction", "entry": entries}, indent=2, ensure_ascii=False)

if len(sys.argv) < 2:
    print(bundle)
    sys.exit()

req = urllib.request.Request(sys.argv[1], data=bundle.encode("utf-8"), method="POST",
                             headers={"Content-Type": "application/fhir+json", "Accept": "application/fhir+json"})
try:
    with urllib.request.urlopen(req) as resp:
        for entry in json.load(resp).get("entry", []):
            print(entry["response"]["status"], entry["response"].get("location", ""))
except urllib.error.HTTPError as e:
    print(f"HTTP {e.code}:", e.read().decode("utf-8", "replace"), file=sys.stderr)
    sys.exit(1)
