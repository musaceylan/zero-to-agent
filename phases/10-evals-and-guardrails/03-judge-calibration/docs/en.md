# 138 · Judge calibration

[LLM as judge](../../../10-evals-and-guardrails/02-llm-as-judge/docs/en.md) · [Phase index](../../) · [Agent metrics](../../../10-evals-and-guardrails/04-agent-metrics/docs/en.md)

## The idea

Use disagreements to refine the rubric and verify changes on held-out examples.

| Start | Operation | Outcome |
| --- | --- | --- |
| Human labels | Compare model ratings | Inspect mismatches |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#138) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/03-judge-calibration/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[1, 2]
```

</details>

## Experiment

Flip the third verdict. Which examples need human review?

Record your prediction, the observed change and one limitation of the example.
