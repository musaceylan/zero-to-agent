"""Offline exercise 068 — Step & cost limits."""

spent = 0
for step in range(3):
    if spent + 4 > 10:
        break
    spent += 4
    print(step + 1, spent)
