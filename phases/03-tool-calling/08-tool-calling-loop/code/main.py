"""Offline exercise 038 — Tool-calling loop."""

requests = [("a", 7), ("b", 8)]
results = {call: {7: "open", 8: "closed"}[key] for call, key in requests}
for call, _ in reversed(requests):
    print(call, results[call])
