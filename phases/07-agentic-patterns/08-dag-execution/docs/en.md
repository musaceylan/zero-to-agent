# 098 · DAG execution

[Plan validation](../../../07-agentic-patterns/07-plan-validation/docs/en.md) · [Phase index](../../) · [Replanning](../../../07-agentic-patterns/09-replanning/docs/en.md)

## The idea

A directed acyclic graph allows independent tasks to run together while preserving prerequisites.

| Start | Operation | Outcome |
| --- | --- | --- |
| Fetch A + B | Wait for both | Join at C |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#98) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/08-dag-execution/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['A', 'B']
['C']
```

</details>

## Experiment

Make B depend on A. How many execution waves remain?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[Predict the critical path](../../../../projects/work-plan/) includes a diagram, a worked scenario and interview questions.
