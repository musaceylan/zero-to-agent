"""Offline exercise 023 — Transformer."""

tokens = [1, 3, 2]
for i, token in enumerate(tokens):
    context = sum(tokens[:i+1]) / (i+1)
    mixed = token + context
    print(mixed + max(0, mixed))
