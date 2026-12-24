# 050 · Ordering for cache hits

[Lost in the middle](../../../04-context-memory-rag/04-lost-in-the-middle/docs/en.md) · [Phase index](../../) · [Context failure modes](../../../04-context-memory-rag/06-context-failure-modes/docs/en.md)

## The idea

Place reusable content first when caching depends on matching the beginning of a request.

| Start | Operation | Outcome |
| --- | --- | --- |
| Stable instructions | Append variable text | Shared prefix |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#50) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/05-ordering-for-cache-hits/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
2
0
```

</details>

## Experiment

Place the question before the tools. Count reusable prefix items.

Record your prediction, the observed change and one limitation of the example.
