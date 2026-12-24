"""Offline exercise 018 — Indic token cost."""

for word in ["hello", "नमस्ते"]:
    print(word, len(word), len(word.encode()))
