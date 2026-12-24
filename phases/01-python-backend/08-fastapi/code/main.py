"""Offline exercise 008 — FastAPI."""

def route(path):
    prefix, _, value = path.rpartition("/")
    if prefix != "/items":
        return 404
    return int(value) if value.isdecimal() else "validation error"

print(route("/items/7"))
