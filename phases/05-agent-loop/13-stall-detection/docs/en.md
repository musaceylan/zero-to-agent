# 073 · Stall detection

[Compounding errors](../../../05-agent-loop/12-compounding-errors/docs/en.md) · [Phase index](../../) · [Completion checks](../../../05-agent-loop/14-completion-checks/docs/en.md)

## The idea

Track a meaningful signal such as verified subtasks and intervene after a bounded plateau.

| Start | Operation | Outcome |
| --- | --- | --- |
| 3 unchanged checks | Threshold reached | Ask for help |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#73) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/13-stall-detection/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
stalled
```

</details>

## Experiment

Insert a new milestone after the second unchanged check. Does the stall counter reset?

Record your prediction, the observed change and one limitation of the example.
