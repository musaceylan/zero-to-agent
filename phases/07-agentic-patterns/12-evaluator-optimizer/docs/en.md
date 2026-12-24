# 102 · Evaluator–optimizer

[Reflection](../../../07-agentic-patterns/11-reflection/docs/en.md) · [Phase index](../../) · [Long-running agents](../../../07-agentic-patterns/13-long-running-agents/docs/en.md)

## The idea

Separate generation and evaluation, then iterate until a criterion or attempt limit is reached.

| Start | Operation | Outcome |
| --- | --- | --- |
| Candidate | Score and critique | Revise ↺ |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#102) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/12-evaluator-optimizer/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
the confirmed release is version 4.3
confirmed release is version 4.3
release is version 4.3
is version 4.3
```

</details>

## Experiment

Start with a shorter candidate. How many rounds does this length rubric need?

Record your prediction, the observed change and one limitation of the example.
