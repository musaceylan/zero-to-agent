"""Offline exercise 009 — SSE streaming."""

stream = "data: queued\n\ndata: done\n\n"
for event in stream.strip().split("\n\n"):
    print(event.removeprefix("data: "))
