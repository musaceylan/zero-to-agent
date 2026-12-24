# 112 · Handoff pattern

[Manager pattern](../../../08-multi-agent/06-manager-pattern/docs/en.md) · [Phase index](../../) · [Parallel fan-out](../../../08-multi-agent/08-parallel-fan-out/docs/en.md)

## The idea

The receiving agent takes over the next turn with a scoped task summary.

| Start | Operation | Outcome |
| --- | --- | --- |
| Triage agent | Transfer control | Billing replies |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#112) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/07-handoff-pattern/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'owner': 'billing', 'category': 'billing'}
```

</details>

## Experiment

Change the category. Who owns the next turn?

Record your prediction, the observed change and one limitation of the example.
