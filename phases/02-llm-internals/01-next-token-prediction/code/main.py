"""Offline exercise 016 — Next-token prediction."""

from collections import Counter

counts = Counter(["blue", "clear", "blue"])
for token, count in counts.items():
    print(token, round(count / counts.total(), 3))
