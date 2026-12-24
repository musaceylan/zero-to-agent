# 106 · When to split agents

[pass^k reliability](../../../07-agentic-patterns/15-pass-k-reliability/docs/en.md) · [Phase index](../../) · [Handoff token cost](../../../08-multi-agent/02-handoff-token-cost/docs/en.md)

## The idea

Split a task when specialization or isolation justifies the coordination overhead.

| Start | Operation | Outcome |
| --- | --- | --- |
| Research and review | Separate duties | Independent checks |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#106) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/01-when-to-split-agents/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
distinct permissions 2
```

</details>

## Experiment

Make both roles use identical capabilities. Is isolation still useful?

Record your prediction, the observed change and one limitation of the example.
