"""Offline exercise 117 — Team failure modes."""

visited = set()
owner = "A"
while owner not in visited and owner != "finish":
    visited.add(owner)
    owner = {"A": "B", "B": "A"}[owner]
print("cycle" if owner in visited else "done")
