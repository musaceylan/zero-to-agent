# 053 · History compression

[Memory types](../../../04-context-memory-rag/07-memory-types/docs/en.md) · [Phase index](../../) · [Persisted chat turns](../../../04-context-memory-rag/09-persisted-chat-turns/docs/en.md)

## The idea

Keep constraints, unresolved questions and source references so compression preserves critical details.

| Start | Operation | Outcome |
| --- | --- | --- |
| 40 turns | Summarize decisions | Short handoff |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#53) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/08-history-compression/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['use 4.3', 'test device']
```

</details>

## Experiment

Add a pending question. What would a last-message-only summary lose?

Record your prediction, the observed change and one limitation of the example.
