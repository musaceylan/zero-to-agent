"""Offline exercise 056 — Chunking."""

words = "Bluetooth drops after update version four".split()
width, overlap = 3, 1
for start in range(0, len(words), width-overlap):
    print(start, " ".join(words[start:start+width]))
    if start + width >= len(words):
        break
