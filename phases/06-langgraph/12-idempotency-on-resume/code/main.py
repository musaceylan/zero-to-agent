"""Offline exercise 087 — Idempotency on resume."""

receipts = {}
for op in ["send7", "send7"]:
    if op not in receipts:
        receipts[op] = len(receipts) + 1
    print("receipt", receipts[op])
