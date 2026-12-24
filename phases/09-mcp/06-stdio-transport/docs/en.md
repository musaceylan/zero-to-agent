# 126 · stdio transport

[Prompts](../../../09-mcp/05-prompts/docs/en.md) · [Phase index](../../) · [Streamable HTTP](../../../09-mcp/07-streamable-http/docs/en.md)

## The idea

A client can launch a subprocess and exchange protocol messages over standard input and output.

| Start | Operation | Outcome |
| --- | --- | --- |
| Local client | Standard streams | Server process |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#126) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/06-stdio-transport/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
tools/list
```

</details>

## Experiment

Add another message. Which delimiter marks the frame boundary?

Record your prediction, the observed change and one limitation of the example.
