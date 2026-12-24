import json
from pathlib import Path

chapters = []
for line in Path("topics.txt").read_text().splitlines():
    if line.startswith("#"):
        chapters.append([line[1:], []])
    else:
        fields = line.split("|")
        assert len(fields) == 5 and all(fields), line
        chapters[-1][1].append(fields)
assert len(chapters) == 10 and all(len(rows) == 15 for _, rows in chapters)
payload = json.dumps(chapters, ensure_ascii=False).replace("<", r"\u003c")
Path("index.html").write_text(Path("template.html").read_text().replace("DATA_HERE", payload).replace("LAB_HERE", Path("lab.html").read_text()).replace("MODEL_HERE", Path("models.mjs").read_text().replace("export function", "function")))
