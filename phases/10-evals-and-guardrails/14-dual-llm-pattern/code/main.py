"""Offline exercise 149 — Dual-LLM pattern."""

reader = {"state": "open", "text": "untrusted"}
if reader["state"] in {"open", "closed"}:
    print({"state": reader["state"]})
