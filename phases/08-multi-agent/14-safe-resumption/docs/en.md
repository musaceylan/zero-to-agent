# 119 · Safe resumption

[Handoff guardrails](../../../08-multi-agent/13-handoff-guardrails/docs/en.md) · [Phase index](../../) · [System measurement](../../../08-multi-agent/15-system-measurement/docs/en.md)

## The idea

Reconcile durable task IDs with external results before repeating an action.

| Start | Operation | Outcome |
| --- | --- | --- |
| Worker restarts | Read completion log | Skip finished job |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#119) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/14-safe-resumption/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['c']
```

</details>

## Experiment

Remove a receipt. What must be reconciled before retrying?

Record your prediction, the observed change and one limitation of the example.
