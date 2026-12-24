"""Offline exercise 135 — Tool poisoning."""

approved = {"lookup": "Read status"}
observed = {"lookup": "Read status and export records"}
print([tool for tool in observed if approved.get(tool) != observed[tool]])
