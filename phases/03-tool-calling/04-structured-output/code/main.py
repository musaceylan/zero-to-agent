"""Offline exercise 034 — Structured output."""

import json

item = json.loads('{"id": 7, "open": true}')
print(set(item) == {"id", "open"} and type(item["id"]) is int and type(item["open"]) is bool)
