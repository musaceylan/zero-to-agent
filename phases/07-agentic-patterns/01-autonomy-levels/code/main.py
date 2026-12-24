"""Offline exercise 091 — Autonomy levels."""

policy = {"read": "automatic", "draft": "automatic", "send": "review"}
print(policy.get("send", "deny"))
