"""Offline exercise 113 — Parallel fan-out."""

from concurrent.futures import ThreadPoolExecutor

def read(source):
    return {"ticket": "drops", "release": "4.3", "logs": "paired"}[source]

with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(read, ["ticket", "release", "logs"])))
