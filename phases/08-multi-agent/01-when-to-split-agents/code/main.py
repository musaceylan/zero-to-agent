"""Offline exercise 106 — When to split agents."""

roles = {"research": {"read"}, "publish": {"write"}}
print("distinct permissions", len({frozenset(v) for v in roles.values()}))
