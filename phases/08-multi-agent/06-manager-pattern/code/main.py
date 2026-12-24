"""Offline exercise 111 — Manager pattern."""

def manager(worker):
    return "Manager reports " + worker()

print(manager(lambda: "ticket open"))
