"""Offline exercise 041 — Retry stacking."""

attempts = [(app, sdk) for app in range(3) for sdk in range(3)]
print(len(attempts))
