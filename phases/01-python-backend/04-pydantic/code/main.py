"""Offline exercise 004 — Pydantic."""

def parse_id(raw):
    return int(raw) if isinstance(raw, str) and raw.isdecimal() else None

print([parse_id(value) for value in ("42", "abc")])
