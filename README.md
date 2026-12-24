# Agent Atlas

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
