# 048 · Token budgeting

[Context engineering](../../../04-context-memory-rag/02-context-engineering/docs/en.md) · [Phase index](../../) · [Lost in the middle](../../../04-context-memory-rag/04-lost-in-the-middle/docs/en.md)

## The idea

Count instructions and tool definitions alongside user text when allocating space.

| Start | Operation | Outcome |
| --- | --- | --- |
| 8k window | Reserve 2k output | 6k for inputs |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#48) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/03-token-budgeting/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
5500
```

</details>

## Experiment

Reserve 4000 output tokens. What is left for passages?

Record your prediction, the observed change and one limitation of the example.
