# 056 · Chunking

[Memory write gates](../../../04-context-memory-rag/10-memory-write-gates/docs/en.md) · [Phase index](../../) · [pgvector search](../../../04-context-memory-rag/12-pgvector-search/docs/en.md)

## The idea

Keep enough surrounding text to interpret each passage and retain its source location.

| Start | Operation | Outcome |
| --- | --- | --- |
| Long manual | Split by headings | Searchable sections |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#56) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/11-chunking/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
0 Bluetooth drops after
2 after update version
4 version four
```

</details>

## Experiment

Change overlap to zero. Which phrase now straddles a boundary?

Record your prediction, the observed change and one limitation of the example.
