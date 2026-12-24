# 078 · Nodes & edges

[Graph state](../../../06-langgraph/02-graph-state/docs/en.md) · [Phase index](../../) · [Conditional edges](../../../06-langgraph/04-conditional-edges/docs/en.md)

## The idea

Nodes perform work. Edges specify which work comes next.

| Start | Operation | Outcome |
| --- | --- | --- |
| Read ticket | Follow edge | Draft reply |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#78) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/03-nodes-edges/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
7
```

</details>

## Experiment

Reverse the two nodes. Why does order matter?

Record your prediction, the observed change and one limitation of the example.
