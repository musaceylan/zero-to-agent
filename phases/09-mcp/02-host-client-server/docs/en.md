# 122 · Host, client & server

[MCP and N × M](../../../09-mcp/01-mcp-and-n-m/docs/en.md) · [Phase index](../../) · [MCP tools](../../../09-mcp/03-mcp-tools/docs/en.md)

## The idea

The host manages clients. Each client communicates with a server exposing capabilities.

| Start | Operation | Outcome |
| --- | --- | --- |
| Host application | MCP client | Service server |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#122) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/02-host-client-server/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'issues': 'client-0', 'docs': 'client-1'}
```

</details>

## Experiment

Add another service. How many client connections does the host own?

Record your prediction, the observed change and one limitation of the example.
