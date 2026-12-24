"""Offline exercise 079 — Conditional edges."""

def route(state):
    return "page" if state["urgent"] else "queue"

print(route({"urgent": True}))
