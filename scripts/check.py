"""Exercise every documented example and check its recorded output."""
import re
import subprocess
import sys
from pathlib import Path

examples = sorted(Path("phases").glob("*/*/code/main.py"))
assert len(examples) == 150, len(examples)
for example in examples:
    lesson = (example.parents[1] / "docs/en.md").read_text()
    expected = lesson.split("```text\n")[1].split("```")[0]
    result = subprocess.run([sys.executable, str(example)], capture_output=True,
                            text=True, timeout=5, check=True)
    assert result.stdout == expected, (example, result.stdout, expected)
    assert f"python3 {example}" in lesson, example
print(f"{len(examples)} examples matched the documented results.")


for page in Path(".").rglob("*.md"):
    if any(part.startswith(".") for part in page.parts):
        continue
    for href in re.findall(r"\]\(([^)]+)\)", page.read_text()):
        if not href.startswith(("https://", "http://", "#")):
            assert (page.parent / href).exists(), (page, href)
print("Local Markdown links resolved.")
