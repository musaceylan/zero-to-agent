# 033 · Streaming responses

[Claude SDK](../../../03-tool-calling/02-claude-sdk/docs/en.md) · [Phase index](../../) · [Structured output](../../../03-tool-calling/04-structured-output/docs/en.md)

## The idea

Append partial text as it arrives and wait for completion before treating the answer as final.

| Start | Operation | Outcome |
| --- | --- | --- |
| One generation | Read deltas | Growing answer |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#33) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/03-streaming-responses/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
Tick
Ticket
Ticket open
```

</details>

## Experiment

Drop the final chunk. Why is a completion signal useful?

Record your prediction, the observed change and one limitation of the example.
