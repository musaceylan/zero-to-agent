"""Offline exercise 141 — OpenTelemetry traces."""

spans = [(0, 3), (1, 5)]
print("work", sum(end-start for start, end in spans))
print("elapsed", max(end for _, end in spans) - min(start for start, _ in spans))
