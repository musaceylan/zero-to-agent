# 049 · Lost in the middle

[Token budgeting](../../../04-context-memory-rag/03-token-budgeting/docs/en.md) · [Phase index](../../) · [Ordering for cache hits](../../../04-context-memory-rag/05-ordering-for-cache-hits/docs/en.md)

## The idea

Some models miss evidence buried in long inputs. Test the same fact at different positions.

| Start | Operation | Outcome |
| --- | --- | --- |
| Long document | Move key fact | Compare accuracy |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#49) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/04-lost-in-the-middle/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
id=7 noise noise noise noise
noise noise id=7 noise noise
noise noise noise noise id=7
```

</details>

## Experiment

Move the same fact through five positions. What would you measure with a real model?

Record your prediction, the observed change and one limitation of the example.
