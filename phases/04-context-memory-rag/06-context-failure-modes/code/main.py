"""Offline exercise 051 — Context failure modes."""

rules = [(2, "14 days"), (1, "7 days")]
print(max(rules, key=lambda r: r[0])[1])
