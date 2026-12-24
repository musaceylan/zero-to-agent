"""Offline exercise 044 — LiteLLM fallbacks."""

available = {"primary": False, "backup": True}
allowed = {"primary", "backup"}
print(next((m for m in available if m in allowed and available[m]), "unavailable"))
