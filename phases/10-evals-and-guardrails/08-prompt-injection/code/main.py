"""Offline exercise 143 — Prompt injection."""

requested = "write"
permissions = {"read"}
print("allow" if requested in permissions else "deny")
