# 034 · Structured output

[Streaming responses](../../../03-tool-calling/03-streaming-responses/docs/en.md) · [Phase index](../../) · [Pydantic validation](../../../03-tool-calling/05-pydantic-validation/docs/en.md)

## The idea

A schema controls the shape of an answer. The values still need factual checks.

| Start | Operation | Outcome |
| --- | --- | --- |
| Ticket text | Constrain format | Typed fields |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#34) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/04-structured-output/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
True
```

</details>

## Experiment

Remove the ID. What contract did the answer violate?

Record your prediction, the observed change and one limitation of the example.
