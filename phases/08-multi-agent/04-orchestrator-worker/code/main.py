"""Offline exercise 109 — Orchestrator–worker."""

workers = {"ticket": lambda: "drops", "release": lambda: "4.3"}
print({name: worker() for name, worker in workers.items()})
