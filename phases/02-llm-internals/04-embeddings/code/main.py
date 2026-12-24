"""Offline exercise 019 — Embeddings."""

axes = ["login", "error"]
for sentence in ["login error", "login reset"]:
    print([sentence.split().count(axis) for axis in axes])
