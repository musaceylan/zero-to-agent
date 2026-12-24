"""Offline exercise 122 — Host, client & server."""

servers = ["issues", "docs"]
clients = {server: f"client-{i}" for i, server in enumerate(servers)}
print(clients)
