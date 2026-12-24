# 140 · Evals in CI

[Agent metrics](../../../10-evals-and-guardrails/04-agent-metrics/docs/en.md) · [Phase index](../../) · [OpenTelemetry traces](../../../10-evals-and-guardrails/06-opentelemetry-traces/docs/en.md)

## The idea

Automated evaluation can block a change when quality drops below an agreed threshold.

| Start | Operation | Outcome |
| --- | --- | --- |
| New commit | Run fixed tests | Flag regression |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#140) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/05-evals-in-ci/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
pass
```

</details>

## Experiment

Lower the current score. What should block a merge?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[Reject an unsupported answer](../../../../projects/release-gate/) includes a diagram, a worked scenario and interview questions.
