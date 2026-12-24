"""Offline exercise 148 — Sandboxing & egress."""

policy = {"file_read": True, "destinations": {"docs.example"}}
print(policy["file_read"], "other.example" in policy["destinations"])
