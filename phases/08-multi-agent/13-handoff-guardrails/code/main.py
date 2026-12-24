"""Offline exercise 118 — Handoff guardrails."""

sender = {"read"}
receiver = {"read", "write"}
print(sorted(sender & receiver))
