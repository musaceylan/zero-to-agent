# 139 · Agent metrics

[Judge calibration](../../../10-evals-and-guardrails/03-judge-calibration/docs/en.md) · [Phase index](../../) · [Evals in CI](../../../10-evals-and-guardrails/05-evals-in-ci/docs/en.md)

## The idea

Track outcome quality alongside cost, latency and policy violations so tradeoffs remain visible.

| Start | Operation | Outcome |
| --- | --- | --- |
| 100 tasks | 82 verified | 82% success |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#139) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/04-agent-metrics/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
success 0.82 cost per success 0.5
```

</details>

## Experiment

Reduce success by ten. What happens to spend per verified result?

Record your prediction, the observed change and one limitation of the example.
