"""Build the self-contained browser guide from the curriculum and web sources."""
import json
from pathlib import Path


def read_chapters():
    chapters = []
    for line in Path("topics.txt").read_text().splitlines():
        if line.startswith("#"):
            chapters.append([line[1:], []])
            continue
        fields = line.split("|")
        if len(fields) != 5 or not all(fields):
            raise ValueError(line)
        chapters[-1][1].append(fields)
    if len(chapters) != 10 or any(len(rows) != 15 for _, rows in chapters):
        raise ValueError("Expected 10 phases of 15 concepts each")
    return chapters


def encode(value):
    return json.dumps(value, ensure_ascii=False).replace("<", r"\u003c")


def build():
    chapters = read_chapters()
    titles = [row[0] for _, rows in chapters for row in rows]
    lessons = sorted(Path("phases").glob("*/*/docs/en.md"))
    if len(lessons) != len(titles):
        raise ValueError("Missing lesson pages")
    paths = []
    for i, (title, doc) in enumerate(zip(titles, lessons), 1):
        if doc.read_text().splitlines()[0] != f"# {i:03} · {title}":
            raise ValueError(f"Unexpected lesson order at {doc}")
        paths.append(doc.parents[1].as_posix())
    html = Path("template.html").read_text()
    html = html.replace("LAB_HERE", Path("lab.html").read_text())
    html = html.replace("MODEL_HERE", Path("models.mjs").read_text().replace("export function", "function"))
    html = html.replace("DATA_HERE", encode(chapters)).replace("PATHS_HERE", encode(paths))
    Path("index.html").write_text(html)


if __name__ == "__main__":
    build()
