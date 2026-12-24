"""Offline exercise 094 — Routers."""

rules = {"invoice": "billing", "login": "support"}
text = "invoice missing"
matches = [route for word, route in rules.items() if word in text]
print(matches[0] if len(matches) == 1 else "triage")
