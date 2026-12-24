# 104 · Progress files

[Long-running agents](../../../07-agentic-patterns/13-long-running-agents/docs/en.md) · [Phase index](../../) · [pass^k reliability](../../../07-agentic-patterns/15-pass-k-reliability/docs/en.md)

## The idea

A durable file can record decisions, checks and open issues across context resets.

| Start | Operation | Outcome |
| --- | --- | --- |
| Completed work | Write next step | New session resumes |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#104) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/14-progress-files/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
review
```

</details>

## Experiment

Change the next task. Which values survive a file round trip?

Record your prediction, the observed change and one limitation of the example.
