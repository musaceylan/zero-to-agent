# 080 · ToolNode

[Conditional edges](../../../06-langgraph/04-conditional-edges/docs/en.md) · [Phase index](../../) · [Controls node](../../../06-langgraph/06-controls-node/docs/en.md)

## The idea

LangGraph’s ToolNode runs registered tools and packages their results for the model.

| Start | Operation | Outcome |
| --- | --- | --- |
| Tool calls | Dispatch functions | Tool messages |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#80) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/05-toolnode/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'tool_call_id': 'a', 'content': 'open'}
```

</details>

## Experiment

Add a second tool. How do you preserve the caller's ID?

Record your prediction, the observed change and one limitation of the example.
