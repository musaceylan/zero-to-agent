"""Offline exercise 011 — Docker."""

image = {"port": 8000}
a, b = image.copy(), image.copy()
a["port"] = 9000
print(a, b)
