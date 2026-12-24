"""Offline exercise 120 — System measurement."""

for name, successes, tokens in [("solo", 8, 8000), ("team", 9, 18000)]:
    print(name, tokens // successes, "tokens per success")
