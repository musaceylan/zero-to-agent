# 067 · Tool errors as values

[Parallel tool calls](../../../05-agent-loop/06-parallel-tool-calls/docs/en.md) · [Phase index](../../) · [Step & cost limits](../../../05-agent-loop/08-step-cost-limits/docs/en.md)

## The idea

A structured error lets the agent distinguish a missing item from temporary downtime.

| Start | Operation | Outcome |
| --- | --- | --- |
| Lookup fails | Return error code | Choose recovery |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#67) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/07-tool-errors-as-values/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'error': 'missing', 'retry': False}
```

</details>

## Experiment

Try ID 7. Which error would justify a retry?

Record your prediction, the observed change and one limitation of the example.
