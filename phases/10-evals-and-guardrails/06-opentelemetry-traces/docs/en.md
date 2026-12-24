# 141 · OpenTelemetry traces

[Evals in CI](../../../10-evals-and-guardrails/05-evals-in-ci/docs/en.md) · [Phase index](../../) · [Arize Phoenix](../../../10-evals-and-guardrails/07-arize-phoenix/docs/en.md)

## The idea

A trace groups timed operations such as retrieval and generation under a common identifier.

| Start | Operation | Outcome |
| --- | --- | --- |
| One request | Linked spans | Timing breakdown |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#141) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/06-opentelemetry-traces/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
work 7
elapsed 5
```

</details>

## Experiment

Move the second span later. Why can total span duration exceed wall time?

Record your prediction, the observed change and one limitation of the example.
