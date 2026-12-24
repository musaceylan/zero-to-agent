"""Offline exercise 112 — Handoff pattern."""

state = {"owner": "triage", "category": "billing"}
state["owner"] = state["category"]
print(state)
