# 051 · Context failure modes

[Ordering for cache hits](../../../04-context-memory-rag/05-ordering-for-cache-hits/docs/en.md) · [Phase index](../../) · [Memory types](../../../04-context-memory-rag/07-memory-types/docs/en.md)

## The idea

Stale or contradictory evidence can mislead the model even when retrieval finds the right topic.

| Start | Operation | Outcome |
| --- | --- | --- |
| Old and new policy | Check effective date | Keep current rule |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#51) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/06-context-failure-modes/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
14 days
```

</details>

## Experiment

Reverse the input order. Which release stays current?

Record your prediction, the observed change and one limitation of the example.
