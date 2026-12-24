"""Offline exercise 098 — DAG execution."""

from graphlib import TopologicalSorter

graph = TopologicalSorter({"A": [], "B": [], "C": ["A", "B"]})
graph.prepare()
while graph.is_active():
    ready = graph.get_ready()
    print(sorted(ready))
    graph.done(*ready)
