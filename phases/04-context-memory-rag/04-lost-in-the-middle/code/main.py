"""Offline exercise 049 — Lost in the middle."""

for pos in [0, 2, 4]:
    prompt = ["noise"] * 5
    prompt[pos] = "id=7"
    print(" ".join(prompt))
