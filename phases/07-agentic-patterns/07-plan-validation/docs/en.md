# 097 · Plan validation

[Plans as data](../../../07-agentic-patterns/06-plans-as-data/docs/en.md) · [Phase index](../../) · [DAG execution](../../../07-agentic-patterns/08-dag-execution/docs/en.md)

## The idea

Check that dependencies exist and the plan can actually start.

| Start | Operation | Outcome |
| --- | --- | --- |
| A needs B | B needs A | Reject cycle |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#97) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/07-plan-validation/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
cycle
```

</details>

## Experiment

Remove B's dependency on A. Is there now a valid order?

Record your prediction, the observed change and one limitation of the example.
