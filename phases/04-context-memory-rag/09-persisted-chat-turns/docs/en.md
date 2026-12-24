# 054 · Persisted chat turns

[History compression](../../../04-context-memory-rag/08-history-compression/docs/en.md) · [Phase index](../../) · [Memory write gates](../../../04-context-memory-rag/10-memory-write-gates/docs/en.md)

## The idea

Saving ordered messages lets an authorized user resume a conversation later.

| Start | Operation | Outcome |
| --- | --- | --- |
| Message arrives | Store by thread | Reload dialogue |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#54) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/09-persisted-chat-turns/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[('hi',), ('ok',)]
```

</details>

## Experiment

Change the target thread. Can the original ordering be reconstructed?

Record your prediction, the observed change and one limitation of the example.
