"""Offline exercise 129 — Building an MCP server."""

def lookup(key):
    if type(key) is not int:
        raise ValueError("integer ID required")
    return {7: "open"}.get(key, "missing")

handlers = {"lookup": lookup}
print(handlers["lookup"](7))
