# 091 · Autonomy levels

[30-run reliability test](../../../06-langgraph/15-30-run-reliability-test/docs/en.md) · [Phase index](../../) · [Per-action approval](../../../07-agentic-patterns/02-per-action-approval/docs/en.md)

## The idea

Set the level of independence according to the consequences of each action.

| Start | Operation | Outcome |
| --- | --- | --- |
| Draft suggestion | Request approval | Execute if allowed |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#91) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/01-autonomy-levels/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
review
```

</details>

## Experiment

Change draft to send. Which action requires human oversight?

Record your prediction, the observed change and one limitation of the example.
