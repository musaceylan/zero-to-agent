# 068 · Step & cost limits

[Tool errors as values](../../../05-agent-loop/07-tool-errors-as-values/docs/en.md) · [Phase index](../../) · [Repeated calls](../../../05-agent-loop/09-repeated-calls/docs/en.md)

## The idea

Check both limits before starting more work and reserve room for the next call.

| Start | Operation | Outcome |
| --- | --- | --- |
| 10 steps or $1 | Spend reaches $1 | Stop at step 6 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#68) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/08-step-cost-limits/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
1 4
2 8
```

</details>

## Experiment

Raise the budget to 20. Which limit binds now?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[A loop with an explicit stopping rule](../../../../projects/investigator/) includes a diagram, a worked scenario and interview questions.
