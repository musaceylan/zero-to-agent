"""Offline exercise 002 — uv & virtual environments."""

base_prefix = "/usr"
for prefix in ["/usr", "project/.venv"]:
    print(prefix, "isolated", prefix != base_prefix)
