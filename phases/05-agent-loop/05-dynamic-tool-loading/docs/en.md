# 065 · Dynamic tool loading

[Tool design](../../../05-agent-loop/04-tool-design/docs/en.md) · [Phase index](../../) · [Parallel tool calls](../../../05-agent-loop/06-parallel-tool-calls/docs/en.md)

## The idea

Expose relevant capabilities for this turn and enforce permissions again at execution.

| Start | Operation | Outcome |
| --- | --- | --- |
| Billing intent | Select billing tools | Smaller tool list |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#65) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/05-dynamic-tool-loading/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['status']
```

</details>

## Experiment

Change the intent to unknown. Which tools should remain visible?

Record your prediction, the observed change and one limitation of the example.
