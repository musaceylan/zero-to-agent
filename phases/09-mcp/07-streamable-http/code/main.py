"""Offline exercise 127 — Streamable HTTP."""

parsers = {"application/json": "JSON", "text/event-stream": "SSE"}
print(parsers.get("application/json", "unsupported"))
