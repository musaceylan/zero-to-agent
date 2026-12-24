"""Offline exercise 138 — Judge calibration."""

human = [1, 0, 1, 0]
judge = [1, 1, 0, 0]
print([i for i, (a, b) in enumerate(zip(human, judge, strict=True)) if a != b])
