"""Offline exercise 080 — ToolNode."""

tools = {"status": lambda: "open"}
call = {"id": "a", "name": "status"}
print({"tool_call_id": call["id"], "content": tools[call["name"]]()})
