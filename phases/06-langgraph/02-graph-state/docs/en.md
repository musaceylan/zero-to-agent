# 077 · Graph state

[LangGraph basics](../../../06-langgraph/01-langgraph-basics/docs/en.md) · [Phase index](../../) · [Nodes & edges](../../../06-langgraph/03-nodes-edges/docs/en.md)

## The idea

State is the structured information that later nodes can read and update.

| Start | Operation | Outcome |
| --- | --- | --- |
| ticket = 7 | Add status | 7 · open |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#77) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/02-graph-state/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'ticket': 7, 'status': 'open'}
```

</details>

## Experiment

Overwrite ticket in the update. Which field wins?

Record your prediction, the observed change and one limitation of the example.
