# 052 · Memory types

[Context failure modes](../../../04-context-memory-rag/06-context-failure-modes/docs/en.md) · [Phase index](../../) · [History compression](../../../04-context-memory-rag/08-history-compression/docs/en.md)

## The idea

Working context serves the current task. Durable memory can preserve approved preferences across tasks.

| Start | Operation | Outcome |
| --- | --- | --- |
| Current exchange | Save preference | Future sessions |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#52) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/07-memory-types/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'language': 'en'}
```

</details>

## Experiment

Start another turn. Which value survives a cleared session?

Record your prediction, the observed change and one limitation of the example.
