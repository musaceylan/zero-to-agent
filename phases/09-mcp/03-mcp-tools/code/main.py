"""Offline exercise 123 — MCP tools."""

tools = {"lookup": lambda key: {7: "open"}.get(key)}
print("tools/list", list(tools))
print("tools/call", tools["lookup"](7))
