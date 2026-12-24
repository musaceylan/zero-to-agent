# 107 · Handoff token cost

[When to split agents](../../../08-multi-agent/01-when-to-split-agents/docs/en.md) · [Phase index](../../) · [Context isolation](../../../08-multi-agent/03-context-isolation/docs/en.md)

## The idea

Each recipient processes its own copy. Trim irrelevant context before distributing it.

| Start | Operation | Outcome |
| --- | --- | --- |
| 2k-token brief | Send to 4 workers | 8k input tokens |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#107) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/02-handoff-token-cost/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
8000 input tokens
4000 input tokens
```

</details>

## Experiment

Halve the context per worker. What is the aggregate saving?

Record your prediction, the observed change and one limitation of the example.
