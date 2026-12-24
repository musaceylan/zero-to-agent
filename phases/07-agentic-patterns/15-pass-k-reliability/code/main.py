"""Offline exercise 105 — pass^k reliability."""

p, k = 0.9, 3
print("all", round(p**k, 4), "any", round(1 - (1-p)**k, 4))
