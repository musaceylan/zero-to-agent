"""Offline exercise 020 — Cosine similarity."""

from math import hypot

def cosine(a, b):
    size = hypot(*a) * hypot(*b)
    if not size:
        raise ValueError("undefined for a zero vector")
    return sum(x*y for x, y in zip(a, b, strict=True)) / size

print(cosine((1, 0), (2, 0)))
