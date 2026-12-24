# 081 · Controls node

[ToolNode](../../../06-langgraph/05-toolnode/docs/en.md) · [Phase index](../../) · [Verification node](../../../06-langgraph/07-verification-node/docs/en.md)

## The idea

A custom node can enforce budget and permission rules before a tool runs.

| Start | Operation | Outcome |
| --- | --- | --- |
| Proposed write | Check policy | Allow or pause |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#81) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/06-controls-node/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
pause
```

</details>

## Experiment

Allow writes but exhaust the budget. Should execution proceed?

Record your prediction, the observed change and one limitation of the example.
