"""Offline exercise 144 — Indirect injection."""

items = [("policy", "read"), ("document", "send")]
print([op for source, op in items if source == "policy"])
