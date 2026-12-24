# 130 · MCP client in an agent

[Building an MCP server](../../../09-mcp/09-building-an-mcp-server/docs/en.md) · [Phase index](../../) · [Tenant scoping](../../../09-mcp/11-tenant-scoping/docs/en.md)

## The idea

The host translates discovered capabilities into model choices and mediates execution.

| Start | Operation | Outcome |
| --- | --- | --- |
| Discover tools | Approve selected call | Return result |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#130) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/10-mcp-client-in-an-agent/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['lookup']
```

</details>

## Experiment

Remove approval. Which proposed operation remains callable?

Record your prediction, the observed change and one limitation of the example.
