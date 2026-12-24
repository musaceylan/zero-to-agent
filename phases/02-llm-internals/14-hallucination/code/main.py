"""Offline exercise 029 — Hallucination."""

source = {"version": "4.3"}
claims = {"date": "June 4", "version": "4.3"}
print([k for k, v in claims.items() if source.get(k) != v])
