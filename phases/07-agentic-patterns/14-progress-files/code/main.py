"""Offline exercise 104 — Progress files."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "progress.json"
    path.write_text(json.dumps({"next": "review"}))
    print(json.loads(path.read_text())["next"])
