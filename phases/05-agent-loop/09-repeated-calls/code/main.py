"""Offline exercise 069 — Repeated calls."""

seen = set()
for call in [("lookup", 7), ("lookup", 7)]:
    if call in seen:
        print("repeat", call)
        break
    seen.add(call)
