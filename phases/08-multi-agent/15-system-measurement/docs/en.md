# 120 · System measurement

[Safe resumption](../../../08-multi-agent/14-safe-resumption/docs/en.md) · [Phase index](../../) · [MCP and N × M](../../../09-mcp/01-mcp-and-n-m/docs/en.md)

## The idea

Compare verified outcomes and total expense across the whole team, including coordination.

| Start | Operation | Outcome |
| --- | --- | --- |
| Single vs team | Same test tasks | Quality, time, cost |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#120) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/15-system-measurement/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
solo 1000 tokens per success
team 2000 tokens per success
```

</details>

## Experiment

Double coordination costs. Is the extra verified result worth it?

Record your prediction, the observed change and one limitation of the example.
