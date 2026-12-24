"""Offline exercise 022 — Self-attention."""

from math import exp

query, keys, values = 1, [1, 0], [10, 2]
scores = [exp(query*k) for k in keys]
weights = [s / sum(scores) for s in scores]
print(round(sum(w*v for w, v in zip(weights, values)), 3))
