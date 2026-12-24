"""Offline exercise 128 — OAuth & token checks."""

claims = {"aud": "tickets", "scope": "read"}
print(claims["aud"] == "tickets" and "read" in claims["scope"].split())
