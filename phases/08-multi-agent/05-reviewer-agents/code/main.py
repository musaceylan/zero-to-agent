"""Offline exercise 110 — Reviewer agents."""

draft, evidence = "4.2", {"release": "4.3"}
print("accept" if draft == evidence["release"] else "revise")
