"""Offline exercise 096 — Plans as data."""

import json

plan = [{"id": "fetch", "needs": []}, {"id": "draft", "needs": ["fetch"]}]
print(json.dumps(plan))
