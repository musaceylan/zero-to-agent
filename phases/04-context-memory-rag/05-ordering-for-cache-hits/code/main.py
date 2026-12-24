"""Offline exercise 050 — Ordering for cache hits."""

from os.path import commonprefix

for layout in [["rules", "tools", "{}"], ["{}", "rules", "tools"]]:
    prompts = [[part.format(q) for part in layout] for q in ["A", "B"]]
    print(len(commonprefix(prompts)))
