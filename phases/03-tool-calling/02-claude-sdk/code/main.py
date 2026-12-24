"""Offline exercise 032 — Claude SDK."""

blocks = [{"type": "text", "text": "Checking"}, {"type": "tool_use", "name": "lookup"}]
for block in blocks:
    print(block.get("text") if block["type"] == "text" else block["name"])
