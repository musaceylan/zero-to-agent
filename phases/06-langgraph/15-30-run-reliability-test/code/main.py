"""Offline exercise 090 — 30-run reliability test."""

trials = [i % 10 != 0 for i in range(30)]
print(sum(trials), "of", len(trials))
