"""Offline exercise 040 — Retries & backoff."""

for retry in range(5):
    print("delay", min(8, 2**retry))
