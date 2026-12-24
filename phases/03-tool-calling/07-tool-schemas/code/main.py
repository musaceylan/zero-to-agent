"""Offline exercise 037 — Tool schemas."""

schema = {"required": ["id"], "properties": {"id": {"type": "integer"}}}
arguments = {}
print("missing", sorted(set(schema["required"]) - arguments.keys()))
