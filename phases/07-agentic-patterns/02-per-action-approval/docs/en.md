# 092 · Per-action approval

[Autonomy levels](../../../07-agentic-patterns/01-autonomy-levels/docs/en.md) · [Phase index](../../) · [Gates](../../../07-agentic-patterns/03-gates/docs/en.md)

## The idea

Bind approval to the exact action and arguments so a changed recipient invalidates it.

| Start | Operation | Outcome |
| --- | --- | --- |
| Send to Ana | Recipient changes | Ask again |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#92) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/02-per-action-approval/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
False
```

</details>

## Experiment

Keep the recipient but edit the body. Should approval still apply?

Record your prediction, the observed change and one limitation of the example.
