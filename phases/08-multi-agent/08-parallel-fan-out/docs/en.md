# 113 · Parallel fan-out

[Handoff pattern](../../../08-multi-agent/07-handoff-pattern/docs/en.md) · [Phase index](../../) · [Merging parallel work](../../../08-multi-agent/09-merging-parallel-work/docs/en.md)

## The idea

Send independent parts of the task to multiple workers at once.

| Start | Operation | Outcome |
| --- | --- | --- |
| One question | Ask A, B and C | Three reports |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#113) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/08-parallel-fan-out/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['drops', '4.3', 'paired']
```

</details>

## Experiment

Reduce max_workers to one. Does the order of returned values change?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[Parallel work with incomplete evidence](../../../../projects/worker-pool/) includes a diagram, a worked scenario and interview questions.
