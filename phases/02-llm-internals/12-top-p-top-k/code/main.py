"""Offline exercise 027 — Top-p & top-k."""

probs = [0.6, 0.3, 0.1]
keep = []
for p in probs:
    keep.append(p)
    if sum(keep) >= 0.8:
        break
print("top-p", keep, "top-k", probs[:2])
