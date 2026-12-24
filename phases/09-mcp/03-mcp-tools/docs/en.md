# 123 · MCP tools

[Host, client & server](../../../09-mcp/02-host-client-server/docs/en.md) · [Phase index](../../) · [Resources](../../../09-mcp/04-resources/docs/en.md)

## The idea

Discover a callable operation and its input schema before requesting execution.

| Start | Operation | Outcome |
| --- | --- | --- |
| tools/list | tools/call | Action result |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#123) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/03-mcp-tools/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
tools/list ['lookup']
tools/call open
```

</details>

## Experiment

Try a missing tool. Which operation discovers names before invocation?

Record your prediction, the observed change and one limitation of the example.
