"""Offline exercise 074 — Completion checks."""

requested = {"state": "closed"}
observed = {"state": "open"}
print("verified" if requested == observed else "unresolved")
