"""Offline exercise 039 — One tool, two providers."""

import json

calls = [{"arguments": '{"id": 7}'}, {"input": {"id": 7}}]
for call in calls:
    args = call["input"] if "input" in call else json.loads(call["arguments"])
    print("lookup", args["id"])
