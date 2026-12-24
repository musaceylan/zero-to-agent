"""Offline exercise 131 — Tenant scoping."""

records = {("A", 7): "open", ("B", 7): "closed"}
principal = "A"
print(records.get((principal, 7)))
