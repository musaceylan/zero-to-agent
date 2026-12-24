# 125 · Prompts

[Resources](../../../09-mcp/04-resources/docs/en.md) · [Phase index](../../) · [stdio transport](../../../09-mcp/06-stdio-transport/docs/en.md)

## The idea

A server can provide reusable prompt templates for a user to invoke.

| Start | Operation | Outcome |
| --- | --- | --- |
| Select template | Supply arguments | Ready messages |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#125) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/05-prompts/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
Summarize ticket 7 using only attached evidence.
```

</details>

## Experiment

Change the ticket argument. What part of the template stays stable?

Record your prediction, the observed change and one limitation of the example.
