"""Offline exercise 147 — Least privilege."""

role = {"read", "write", "delete"}
needed = {"read"}
print(sorted(role & needed))
