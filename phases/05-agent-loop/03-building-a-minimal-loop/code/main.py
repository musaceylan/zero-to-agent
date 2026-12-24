"""Offline exercise 063 — Building a minimal loop."""

def decide(history):
    return "finish" if "open" in history else "lookup"

history = ["status?"]
for _ in range(2):
    action = decide(history)
    history.append(action)
    if action == "finish":
        break
    history.append("open")
print(history)
