"""Offline exercise 102 — Evaluator–optimizer."""

draft = "the confirmed release is version 4.3"
for _ in range(4):
    print(draft)
    if len(draft.split()) <= 3:
        break
    draft = draft.split(" ", 1)[1]
