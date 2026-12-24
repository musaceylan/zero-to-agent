"""Offline exercise 114 — Merging parallel work."""

reports = [("ticket", "4.2"), ("ticket", "4.2"), ("ticket", "4.3")]
merged = {}
for key, value in reports:
    merged.setdefault(key, set()).add(value)
print(sorted(merged["ticket"]))
