"""Offline exercise 076 — LangGraph basics."""

edges = {"START": "triage", "triage": "reply", "reply": "END"}
node = "START"
while node != "END":
    node = edges[node]
    print(node)
