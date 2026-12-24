"""Offline exercise 062 — Agent loop."""

state = {}
for step in range(3):
    if "fix" in state:
        print("answer", state["fix"])
        break
    print("search")
    state.update({"fix": "4.3"})
else:
    print("escalate")
