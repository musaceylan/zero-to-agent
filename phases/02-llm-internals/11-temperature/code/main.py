"""Offline exercise 026 — Temperature."""

from math import exp

def softmax(logits, temperature):
    if temperature <= 0:
        raise ValueError("use a positive temperature")
    weights = [exp((x - max(logits)) / temperature) for x in logits]
    return [round(w / sum(weights), 4) for w in weights]

print(softmax([2, 1], 0.5))
