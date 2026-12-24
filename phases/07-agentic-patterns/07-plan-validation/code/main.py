"""Offline exercise 097 — Plan validation."""

from graphlib import TopologicalSorter, CycleError

try:
    print(list(TopologicalSorter({"A": ["B"], "B": ["A"]}).static_order()))
except CycleError:
    print("cycle")
