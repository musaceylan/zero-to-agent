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


def read_projects():
    projects = []
    for file in Path("projects").glob("*/README.md"):
        text = file.read_text()
        order, title = text.splitlines()[0][2:].split(" · ")
        section = text.split("## Interview practice\n")[1].split("\n## ")[0]
        questions = [item.strip().split("\n\n", 1) for item in section.split("### ")[1:]]
        if len(questions) != 2 or any(len(pair) != 2 for pair in questions):
            raise ValueError(f"Expected two interview questions in {file}")
        projects.append(dict(order=int(order), title=title, folder=file.parent.name, questions=questions))
    projects.sort(key=lambda project: project["order"])
    if [project["order"] for project in projects] != list(range(1, 11)):
        raise ValueError("Expected one project for each phase")
    return projects


def read_exercise(doc):
    text = doc.read_text()
    code = (doc.parents[1] / "code/main.py").read_text().strip()
    result = text.split("```text\n")[1].split("```")[0].rstrip()
    exercise = text.split("## Experiment\n")[1].strip().split("\n\n")[0]
    return code, result, exercise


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
    study = Path("study.js").read_text()
    study = study.replace("PROJECTS_HERE", encode(read_projects()))
    study = study.replace("EXERCISES_HERE", encode([read_exercise(doc) for doc in lessons]))
    simulations = Path("experiments.mjs").read_text().replace("export ", "")
    html = Path("template.html").read_text()
    html = html.replace("STUDY_HTML", Path("study.html").read_text())
    html = html.replace("STUDY_JS", simulations + "\n" + study)
    html = html.replace("LAB_HERE", Path("lab.html").read_text())
    html = html.replace("MODEL_HERE", Path("models.mjs").read_text().replace("export function", "function"))
    html = html.replace("DATA_HERE", encode(chapters)).replace("PATHS_HERE", encode(paths))
    Path("index.html").write_text(html)


if __name__ == "__main__":
    build()
