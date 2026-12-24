"""Offline exercise 136 — Golden datasets."""

gold = [(7, "open"), (8, "closed")]
predictions = {7: "open", 8: "open"}
print([key for key, expected in gold if predictions.get(key) != expected])
