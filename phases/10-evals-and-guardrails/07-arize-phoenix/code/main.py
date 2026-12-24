"""Offline exercise 142 — Arize Phoenix."""

durations_ms = {"retrieval": 640, "generation": 280}
print(max(durations_ms, key=durations_ms.get))
