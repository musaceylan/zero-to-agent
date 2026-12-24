# 032 · Claude SDK

[OpenAI SDK](../../../03-tool-calling/01-openai-sdk/docs/en.md) · [Phase index](../../) · [Streaming responses](../../../03-tool-calling/03-streaming-responses/docs/en.md)

## The idea

Inspect each returned block because a response may include text or a tool request.

| Start | Operation | Outcome |
| --- | --- | --- |
| User message | Messages request | Content blocks |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#32) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/02-claude-sdk/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
Checking
lookup
```

</details>

## Experiment

Remove the text block. What action still needs attention?

Record your prediction, the observed change and one limitation of the example.
