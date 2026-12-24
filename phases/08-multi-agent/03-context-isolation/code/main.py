"""Offline exercise 108 — Context isolation."""

state = {"id": 7, "note": "restricted"}
print({k: state[k] for k in ["id"]})
