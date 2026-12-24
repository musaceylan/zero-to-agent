# 059 · Reranking

[Hybrid search & RRF](../../../04-context-memory-rag/13-hybrid-search-rrf/docs/en.md) · [Phase index](../../) · [Grounding & refusal](../../../04-context-memory-rag/15-grounding-refusal/docs/en.md)

## The idea

A second model examines the shortlist more closely before evidence enters the prompt.

| Start | Operation | Outcome |
| --- | --- | --- |
| 20 retrieved chunks | Score query pairs | Best 3 chunks |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#59) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/14-reranking/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
pairing fix
```

</details>

## Experiment

Remove the fix bonus. How does the shortlist change?

Record your prediction, the observed change and one limitation of the example.
