"""Offline exercise 070 — Silent failures."""

reply = {"http": 200, "updated": 0}
print(reply["http"] == 200 and reply["updated"] == 1)
