"""Offline exercise 012 — Linux & terminal."""

lines = ["INFO start", "WARN retry", "ERROR timeout"]
print(*[line for line in lines if "ERROR" in line])
