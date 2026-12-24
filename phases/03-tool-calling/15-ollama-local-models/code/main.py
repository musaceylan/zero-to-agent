"""Offline exercise 045 — Ollama local models."""

parameters, bits = 8_000_000_000, 4
weights = parameters * bits / 8 / 2**30
print("GiB excluding cache and runtime", round(weights, 2))
