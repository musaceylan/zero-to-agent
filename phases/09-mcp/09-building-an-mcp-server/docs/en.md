# 129 · Building an MCP server

[OAuth & token checks](../../../09-mcp/08-oauth-token-checks/docs/en.md) · [Phase index](../../) · [MCP client in an agent](../../../09-mcp/10-mcp-client-in-an-agent/docs/en.md)

## The idea

Connect a typed tool description to a function that checks access and returns structured results.

| Start | Operation | Outcome |
| --- | --- | --- |
| Define lookup | Register handler | Advertise tool |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#129) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/09-building-an-mcp-server/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
open
```

</details>

## Experiment

Try an invalid argument. What must the server validate before dispatch?

Record your prediction, the observed change and one limitation of the example.
