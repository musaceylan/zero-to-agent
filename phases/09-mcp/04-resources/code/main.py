"""Offline exercise 124 — Resources."""

resources = {"docs://release/4.3": "pairing fix"}
print(resources.get("docs://release/4.3", "missing"))
