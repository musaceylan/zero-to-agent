"""Offline exercise 084 — Checkpoint & resume."""

tasks = ["search", "verify", "reply"]
checkpoint = {"next_step": 1}
print(tasks[checkpoint["next_step"]:])
