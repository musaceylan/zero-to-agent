"""Offline exercise 081 — Controls node."""

def guard(allowed, remaining):
    return "run" if allowed and remaining > 0 else "pause"

print(guard(False, 3))
