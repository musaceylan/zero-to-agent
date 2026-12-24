# 062 · Agent loop

[Agent vs workflow](../../../05-agent-loop/01-agent-vs-workflow/docs/en.md) · [Phase index](../../) · [Building a minimal loop](../../../05-agent-loop/03-building-a-minimal-loop/docs/en.md)

## The idea

Each action changes what the agent knows. Repeat until the goal is met or a limit intervenes.

| Start | Operation | Outcome |
| --- | --- | --- |
| Observe result | Choose action | Observe again |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#62) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/02-agent-loop/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
search
answer 4.3
```

</details>

## Experiment

Remove the fix from the records. Where should the agent stop?

Record your prediction, the observed change and one limitation of the example.
