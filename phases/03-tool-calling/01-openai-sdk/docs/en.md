# 031 · OpenAI SDK

[Precision & recall](../../../02-llm-internals/15-precision-recall/docs/en.md) · [Phase index](../../) · [Claude SDK](../../../03-tool-calling/02-claude-sdk/docs/en.md)

## The idea

The client library handles request formatting and exposes model output to application code.

| Start | Operation | Outcome |
| --- | --- | --- |
| App prompt | SDK request | Response object |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#31) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/01-openai-sdk/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
Open
```

</details>

## Experiment

Add another output text block. Why should a consumer inspect the full response?

Record your prediction, the observed change and one limitation of the example.
