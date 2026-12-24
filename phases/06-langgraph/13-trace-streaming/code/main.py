"""Offline exercise 088 — Trace streaming."""

def trace():
    for number, node in enumerate(["read", "review", "finish"]):
        yield {"seq": number, "node": node}

for event in trace():
    print(event)
