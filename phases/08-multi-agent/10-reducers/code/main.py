"""Offline exercise 115 — Reducers."""

from functools import reduce

print(reduce(lambda a, b: a + b, [["A"], ["B"]], []))
