"""Offline exercise 103 — Long-running agents."""

finished = {"collect", "rank"}
for task in ["collect", "rank", "check", "answer"]:
    if task not in finished:
        print("remaining", task)
