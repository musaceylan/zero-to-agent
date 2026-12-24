"""Offline exercise 075 — Step logging."""

import json

event = {"tool": "lookup", "status": "ok", "payload": "private"}
print(json.dumps({key: event[key] for key in ("tool", "status")}))
