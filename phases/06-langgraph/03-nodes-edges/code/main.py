"""Offline exercise 078 — Nodes & edges."""

nodes = {"double": lambda x: x*2, "add": lambda x: x+1}
value = 3
for node in ["double", "add"]:
    value = nodes[node](value)
print(value)
