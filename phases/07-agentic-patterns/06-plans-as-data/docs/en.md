# 096 · Plans as data

[Voting](../../../07-agentic-patterns/05-voting/docs/en.md) · [Phase index](../../) · [Plan validation](../../../07-agentic-patterns/07-plan-validation/docs/en.md)

## The idea

Structured steps with dependencies can be inspected, reordered and validated before execution.

| Start | Operation | Outcome |
| --- | --- | --- |
| Goal | List steps and IDs | Editable plan |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#96) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/06-plans-as-data/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[{"id": "fetch", "needs": []}, {"id": "draft", "needs": ["fetch"]}]
```

</details>

## Experiment

Add a review step. Can the plan be saved without executing it?

Record your prediction, the observed change and one limitation of the example.
