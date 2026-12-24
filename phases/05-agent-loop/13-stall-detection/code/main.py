"""Offline exercise 073 — Stall detection."""

best = stale = 0
for completed in [1, 1, 1, 1]:
    stale = stale + 1 if completed <= best else 0
    best = max(completed, best)
    if stale >= 3:
        print("stalled")
        break
