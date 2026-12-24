# 136 · Golden datasets

[Tool poisoning](../../../09-mcp/15-tool-poisoning/docs/en.md) · [Phase index](../../) · [LLM as judge](../../../10-evals-and-guardrails/02-llm-as-judge/docs/en.md)

## The idea

Curate representative questions and reviewed answers to compare revisions consistently.

| Start | Operation | Outcome |
| --- | --- | --- |
| Known cases | Expected outcomes | Regression suite |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#136) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/01-golden-datasets/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[8]
```

</details>

## Experiment

Add a missing-ticket case. Does exact matching capture partial credit?

Record your prediction, the observed change and one limitation of the example.
