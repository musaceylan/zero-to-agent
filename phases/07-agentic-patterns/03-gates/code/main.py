"""Offline exercise 093 — Gates."""

checks = {"tests": True, "review": False}
print("release" if all(checks.values()) else "hold")
