"""Offline exercise 053 — History compression."""

events = [("decision", "use 4.3"), ("chat", "thanks"), ("pending", "test device")]
print([value for kind, value in events if kind != "chat"])
