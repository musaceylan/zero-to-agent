"""Offline exercise 133 — Remote MCP servers."""

services = {"local": "stdio", "remote": "https"}
permitted = {"local"}
print([name for name in services if name in permitted])
