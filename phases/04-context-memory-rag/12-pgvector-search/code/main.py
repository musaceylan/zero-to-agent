"""Offline exercise 057 — pgvector search."""

from math import dist

vectors = {"a": (0, 1), "b": (1, 0)}
query = (0.2, 0.9)
print(sorted(vectors, key=lambda name: dist(query, vectors[name])))
