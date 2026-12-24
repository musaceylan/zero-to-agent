"""Offline exercise 065 — Dynamic tool loading."""

tools = {"billing": ["invoice"], "support": ["status"]}
print(tools.get("support", []))
