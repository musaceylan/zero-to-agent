"""Offline exercise 146 — Tool composition risk."""

tools = {"read_private", "send_external"}
print("review required", {"read_private", "send_external"} <= tools)
