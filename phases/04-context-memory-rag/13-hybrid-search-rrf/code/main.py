"""Offline exercise 058 — Hybrid search & RRF."""

from collections import Counter

scores = Counter()
for ranking in [["a", "b"], ["c", "b"]]:
    for rank, doc in enumerate(ranking, 1):
        scores[doc] += 1 / (60 + rank)
print(scores.most_common(1)[0][0])
