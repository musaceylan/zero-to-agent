"""Offline exercise 140 — Evals in CI."""

baseline, current, tolerated = 90, 89, 2
print("pass" if current >= baseline - tolerated else "block")
