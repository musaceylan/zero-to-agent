"""Offline exercise 134 — Versioning & publishing."""

old_required = {"id"}
new_required = {"id", "tenant"}
print("new obligations", sorted(new_required - old_required))
