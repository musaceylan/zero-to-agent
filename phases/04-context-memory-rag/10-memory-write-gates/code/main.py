"""Offline exercise 055 — Memory write gates."""

facts = [("language", True), ("today's room", False)]
consent = True
print([fact for fact, lasting in facts if consent and lasting])
