# 103 · Long-running agents

[Evaluator–optimizer](../../../07-agentic-patterns/12-evaluator-optimizer/docs/en.md) · [Phase index](../../) · [Progress files](../../../07-agentic-patterns/14-progress-files/docs/en.md)

## The idea

Divide work into restartable units and verify each milestone before moving on.

| Start | Operation | Outcome |
| --- | --- | --- |
| Large task | Save milestones | Resume tomorrow |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#103) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/13-long-running-agents/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
remaining check
remaining answer
```

</details>

## Experiment

Add a failed milestone. What would a restart skip?

Record your prediction, the observed change and one limitation of the example.
