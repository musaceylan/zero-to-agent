# 066 · Parallel tool calls

[Dynamic tool loading](../../../05-agent-loop/05-dynamic-tool-loading/docs/en.md) · [Phase index](../../) · [Tool errors as values](../../../05-agent-loop/07-tool-errors-as-values/docs/en.md)

## The idea

Independent lookups can overlap. A dependent lookup must wait for its input.

| Start | Operation | Outcome |
| --- | --- | --- |
| Two independent reads | Run together | Both results |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#66) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/06-parallel-tool-calls/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[70, 80]
```

</details>

## Experiment

Make the second lookup depend on the first ID. Can both still start together?

Record your prediction, the observed change and one limitation of the example.
