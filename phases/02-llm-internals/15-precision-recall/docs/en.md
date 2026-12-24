# 030 · Precision & recall

[Hallucination](../../../02-llm-internals/14-hallucination/docs/en.md) · [Phase index](../../) · [OpenAI SDK](../../../03-tool-calling/01-openai-sdk/docs/en.md)

## The idea

Precision measures correct hits out of returned items. Recall measures how many relevant items were found.

| Start | Operation | Outcome |
| --- | --- | --- |
| 5 hits, 4 correct | 8 relevant in total | 80% P · 50% R |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#30) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/15-precision-recall/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
precision 0.8 recall 0.5
```

</details>

## Experiment

Retrieve item 5 too. Which metric changes more?

Record your prediction, the observed change and one limitation of the example.
