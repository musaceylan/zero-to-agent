# 127 · Streamable HTTP

[stdio transport](../../../09-mcp/06-stdio-transport/docs/en.md) · [Phase index](../../) · [OAuth & token checks](../../../09-mcp/08-oauth-token-checks/docs/en.md)

## The idea

This transport supports HTTP responses and optional event streams for server messages.

| Start | Operation | Outcome |
| --- | --- | --- |
| Client request | HTTP endpoint | JSON or SSE |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#127) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/07-streamable-http/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
JSON
```

</details>

## Experiment

Choose the event stream type. Which parser is selected?

Record your prediction, the observed change and one limitation of the example.
