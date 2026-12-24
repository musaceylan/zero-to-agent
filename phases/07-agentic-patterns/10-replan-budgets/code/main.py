"""Offline exercise 100 — Replan budgets."""

budget = 2
for request in range(3):
    if not budget:
        print("escalate")
        break
    budget -= 1
    print("revision", request + 1)
