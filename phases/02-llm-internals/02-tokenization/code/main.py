"""Offline exercise 017 — Tokenization."""

vocab = ["un", "help", "ful"]
text = "unhelpful"
while text:
    token = max((t for t in vocab if text.startswith(t)), key=len)
    print(token)
    text = text[len(token):]
