"""Offline exercise 071 — Wandering without progress."""

seen = set()
for action, facts in [("A", {7}), ("B", {7}), ("C", set())]:
    print(action, len(facts - seen))
    seen.update(facts)
