# 137 · LLM as judge

[Golden datasets](../../../10-evals-and-guardrails/01-golden-datasets/docs/en.md) · [Phase index](../../) · [Judge calibration](../../../10-evals-and-guardrails/03-judge-calibration/docs/en.md)

## The idea

A model can rate open-ended answers against explicit criteria. Audit its decisions for bias.

| Start | Operation | Outcome |
| --- | --- | --- |
| Answer + rubric | Model grades | Score with reasons |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#137) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/02-llm-as-judge/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
0.5
```

</details>

## Experiment

Remove the citation criterion. How could a judge reward an incomplete answer?

Record your prediction, the observed change and one limitation of the example.
