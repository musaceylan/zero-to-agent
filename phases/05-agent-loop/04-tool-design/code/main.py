"""Offline exercise 064 — Tool design."""

ticket = {"status": "open", "note": "internal"}
def read_status():
    return ticket["status"]

print(read_status())
