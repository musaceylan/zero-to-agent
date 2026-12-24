"""Offline exercise 036 — Tool calling."""

allowed = {"lookup": lambda key: {7: "open"}.get(key)}
action = "lookup"
print(allowed[action](7) if action in allowed else "blocked")
