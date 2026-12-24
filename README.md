# Zero to Agent

**See it. Change it. Build it.**

Three interactive labs and 150 short visual explanations for AI engineers.

![Parallel agents processing a fictional Bluetooth incident](preview.png)

## Try a support investigation

Open [index.html](index.html) locally in your browser after downloading the project. Use Play for an eight-second interval or step through each scene at your own pace.

| Lab | Try this | What to watch |
| --- | --- | --- |
| Sampling | Compare temperatures 0.2 and 2.0, then draw another word | Probability shifts across four possible continuations |
| Retrieval | Move from one passage to two in the last scene | A ticket identifies the symptom. Only the release note identifies the fix. |
| Agents | Toggle parallel workers, then simulate a timeout | The wait drops from ten seconds to five. Losing evidence blocks the answer. |

These simulations use fictional data, fixed similarity scores and illustrative budgets. Sampling uses temperature-scaled probabilities. No live model or vehicle is involved.

## Development

Edit lab.html for scenes, models.mjs for calculations and template.html for the lesson browser. Run from the project root with Python 3 and a recent Node.js version.

```sh
python3 build.py
node --test tests.mjs
python3 -m pip install playwright
python3 -m playwright install chromium
python3 smoke.py
```

The optional CHROME environment variable selects a local Chromium executable. The app itself has no dependencies.

## Next milestones

1. Extend sampling with token splitting, an attention matrix and top-p controls.
2. Replace fixed retrieval scores with a local corpus and computed search rankings.
3. Add a replayable orchestration trace with worker inputs, retries and a cost comparison.

The lesson format draws inspiration from [AI Atlas](https://aiatlas.codefirsttech.ai/). Development references include [Ponytail](https://github.com/DietrichGebert/ponytail) and [Superpowers](https://github.com/obra/superpowers).

## Concept guide

Explore 150 AI engineering topics in ten chapters. Open **index.html** in a browser. No installation, API key or network connection is needed. Use a fragment such as #41 for retry stacking. Practice mode hides the outcome and explanation. Reviewed items are stored locally when browser storage is available.

## Example • Retry stacking

```mermaid
flowchart TD
  R[Request] --> A[Attempt 1]
  R --> B[Attempt 2]
  R --> C[Attempt 3]
  A --> D[Up to 3 calls]
  B --> E[Up to 3 calls]
  C --> F[Up to 3 calls]
  D --> G[Up to 9 total]
  E --> G
  F --> G
```

Each outer attempt can trigger three inner calls. A shared retry budget prevents unexpected traffic.

## Editing

Edit topics.txt using one line per example with five pipe-separated fields. The fields are title, start, step, outcome and explanation. A leading # starts a chapter. Edit template.html for layout or behavior. Run `python3 build.py` from this directory and commit the resulting index.html. The builder checks chapter and field counts. Publish index.html on any static host.

## Scope and sources

The sequence follows [the Instagram roadmap by @datasciencebrain](https://www.instagram.com/reel/DhURBpsv2e-/). Titles are adapted and examples are original. Idempotency appears twice for HTTP retries and graph replay. Diagrams are conceptual examples. Numbers are illustrative.

- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [Model Context Protocol architecture](https://modelcontextprotocol.io/docs/learn/architecture)
- [Agent evaluation](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
