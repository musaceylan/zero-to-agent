# 079 · Conditional edges

[Nodes & edges](../../../06-langgraph/03-nodes-edges/docs/en.md) · [Phase index](../../) · [ToolNode](../../../06-langgraph/05-toolnode/docs/en.md)

## The idea

A routing function selects an outgoing path using current state.

| Start | Operation | Outcome |
| --- | --- | --- |
| Priority check | Urgent or routine? | Page or queue |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#79) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/04-conditional-edges/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
page
```

</details>

## Experiment

Try a routine ticket. Which edge is taken?

Record your prediction, the observed change and one limitation of the example.
