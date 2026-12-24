"""Offline exercise 030 — Precision & recall."""

hits = {1, 2, 3, 4, 9}
relevant = set(range(1, 9))
correct = len(hits & relevant)
print("precision", correct / len(hits), "recall", correct / len(relevant))
