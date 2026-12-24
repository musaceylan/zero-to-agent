"""Offline exercise 059 — Reranking."""

hits = [("pairing guide", 0.9), ("pairing fix", 0.8)]
print(max(hits, key=lambda h: h[1] + 0.2 * ("fix" in h[0]))[0])
