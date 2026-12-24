# 057 · pgvector search

[Chunking](../../../04-context-memory-rag/11-chunking/docs/en.md) · [Phase index](../../) · [Hybrid search & RRF](../../../04-context-memory-rag/13-hybrid-search-rrf/docs/en.md)

## The idea

PostgreSQL with pgvector can store embeddings and retrieve neighbors under a chosen distance metric.

| Start | Operation | Outcome |
| --- | --- | --- |
| Query vector | Rank by distance | Nearest passages |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#57) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/12-pgvector-search/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['a', 'b']
```

</details>

## Experiment

Move the query to (1, 0). Which passage wins this exact distance scan?

Record your prediction, the observed change and one limitation of the example.
