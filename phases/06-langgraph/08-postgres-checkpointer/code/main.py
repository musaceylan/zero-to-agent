"""Offline exercise 083 — Postgres checkpointer."""

import json

state = {"step": 2}
snapshots = {"thread7": json.dumps(state)}
state["step"] += 1
print(json.loads(snapshots["thread7"]))
