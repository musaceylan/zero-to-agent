# 058 · Hybrid search & RRF

[pgvector search](../../../04-context-memory-rag/12-pgvector-search/docs/en.md) · [Phase index](../../) · [Reranking](../../../04-context-memory-rag/14-reranking/docs/en.md)

## The idea

Reciprocal rank fusion rewards items near the top of multiple lists without comparing raw scores.

| Start | Operation | Outcome |
| --- | --- | --- |
| Keyword + vector lists | Sum 1/(k + rank) | Fused ranking |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#58) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/13-hybrid-search-rrf/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
b
```

</details>

## Experiment

Increase the rank constant. Does appearing twice matter more than being first once?

Record your prediction, the observed change and one limitation of the example.
