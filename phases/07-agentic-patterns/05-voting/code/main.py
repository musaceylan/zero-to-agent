"""Offline exercise 095 — Voting."""

from collections import Counter

votes = Counter("ABA")
print([k for k, count in votes.items() if count == max(votes.values())])
