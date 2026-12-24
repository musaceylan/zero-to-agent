"""Offline exercise 052 — Memory types."""

profile = {"language": "en"}
session = {"ticket": 7}
session.clear()
print({**profile, **session})
