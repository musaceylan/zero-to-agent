"""Offline exercise 001 — Python."""

tickets = {1: "low", 2: "normal", 3: "urgent"}
print([key for key, priority in tickets.items() if priority == "urgent"])
