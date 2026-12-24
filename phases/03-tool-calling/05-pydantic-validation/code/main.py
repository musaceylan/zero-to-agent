"""Offline exercise 035 — Pydantic validation."""

def valid(value):
    return type(value) is int and 1 <= value <= 5

print([valid(x) for x in (1, 9, True)])
