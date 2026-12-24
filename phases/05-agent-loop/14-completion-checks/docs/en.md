# 074 · Completion checks

[Stall detection](../../../05-agent-loop/13-stall-detection/docs/en.md) · [Phase index](../../) · [Step logging](../../../05-agent-loop/15-step-logging/docs/en.md)

## The idea

Compare the actual state to the requested outcome before declaring success.

| Start | Operation | Outcome |
| --- | --- | --- |
| “Ticket closed” | Read back status | Still open |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#74) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/14-completion-checks/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
unresolved
```

</details>

## Experiment

Change the observed status to closed. Why use a fresh read?

Record your prediction, the observed change and one limitation of the example.
