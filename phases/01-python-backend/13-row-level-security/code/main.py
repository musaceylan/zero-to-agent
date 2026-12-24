"""Offline exercise 013 — Row-level security."""

rows = [("A", 7), ("B", 8)]
tenant = "A"
print([key for owner, key in rows if owner == tenant])
