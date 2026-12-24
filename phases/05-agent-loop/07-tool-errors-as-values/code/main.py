"""Offline exercise 067 — Tool errors as values."""

def lookup(key):
    if key not in {7: "open"}:
        return {"error": "missing", "retry": False}
    return {"result": "open"}

print(lookup(8))
