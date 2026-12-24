"""Offline exercise 089 — Recursion limits."""

node = "a"
for _ in range(4):
    node = {"a": "b", "b": "a"}[node]
    print(node)
else:
    print("limit reached")
