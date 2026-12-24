# Contributing to Zero to Agent

Pick one concept and keep its visual, exercise and expected output aligned. Use Python 3.10+ and the standard library for the offline exercises. Use fictional data and label any simulated external calls.

1. Edit the five pipe-separated fields in topics.txt for a visual change. Preserve the phase and lesson order because numbered links depend on it.
2. Edit the matching lesson in phases and its code/main.py. Include a problem, a runnable command, expected output and an experiment in docs/en.md.
3. Run these checks from the project root. Commit the regenerated index.html when the browser sources change.

```sh
python3 build.py
python3 scripts/check.py
python3 -B projects/incident-review/test_review.py
node --test tests.mjs
```

The optional browser regression test uses Playwright.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 smoke.py
```

Set CHROME to an existing Chromium executable if needed. The test uses 390 and 1280 pixel viewports. Describe what changed in your pull request and include a screenshot for visual changes.

## Projects and study panels

Each numbered project README supplies a phase title and two interview questions. Preserve the Interview practice heading and the two level-three question headings. The builder reads them into the browser along with the code and recorded output for each lesson. Edit experiments.mjs for the ten slider models and study.html or study.js for the interface.

```sh
python3 -B scripts/test_projects.py
python3 build.py
git diff --exit-code index.html
```

Run the last command after staging the expected build changes. The [optional integration tests](integrations/) require their own Python environment. Provider credentials are unnecessary for those tests.
