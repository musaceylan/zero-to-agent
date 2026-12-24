"""Offline exercise 007 — REST APIs & JSON."""

import json

tickets = {7: {"state": "open"}}
key = int("/tickets/7".split("/")[-1])
print(200 if key in tickets else 404, json.dumps(tickets.get(key)))
