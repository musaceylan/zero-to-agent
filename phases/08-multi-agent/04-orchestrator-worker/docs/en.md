# 109 · Orchestrator–worker

[Context isolation](../../../08-multi-agent/03-context-isolation/docs/en.md) · [Phase index](../../) · [Reviewer agents](../../../08-multi-agent/05-reviewer-agents/docs/en.md)

## The idea

A coordinator breaks down the goal and combines results from specialized workers.

| Start | Operation | Outcome |
| --- | --- | --- |
| Broad question | Assign subquestions | Synthesize findings |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#109) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/04-orchestrator-worker/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'ticket': 'drops', 'release': '4.3'}
```

</details>

## Experiment

Remove the release worker. What evidence is missing?

Record your prediction, the observed change and one limitation of the example.
