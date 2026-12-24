"""Offline exercise 126 — stdio transport."""

import json

wire = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}) + "\n"
for frame in wire.splitlines():
    print(json.loads(frame)["method"])
