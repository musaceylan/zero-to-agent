"""Offline exercise 025 — Mixture of experts."""

scores = [0.1, 0.7, 0.2]
experts = [lambda x: x, lambda x: 2*x, lambda x: x+1]
chosen = sorted(range(3), key=scores.__getitem__, reverse=True)[:2]
weighted = sum(experts[i](3)*scores[i] for i in chosen)
print(round(weighted / sum(scores[i] for i in chosen), 4))
