"""Offline exercise 015 — Idempotency keys."""

results = {}
for key in ["req7", "req7"]:
    if key not in results:
        results[key] = len(results) + 1
    print("ticket", results[key])
