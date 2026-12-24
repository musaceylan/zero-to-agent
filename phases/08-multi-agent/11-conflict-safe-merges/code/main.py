"""Offline exercise 116 — Conflict-safe merges."""

version = 1
for expected in [1, 1]:
    if expected == version:
        version += 1
        print("saved")
    else:
        print("conflict")
