# 132 · Intent-shaped tools

[Tenant scoping](../../../09-mcp/11-tenant-scoping/docs/en.md) · [Phase index](../../) · [Remote MCP servers](../../../09-mcp/13-remote-mcp-servers/docs/en.md)

## The idea

A tool named for the user’s goal can expose a narrower operation than a generic database interface.

| Start | Operation | Outcome |
| --- | --- | --- |
| User needs status | order_status(7) | Shipped |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#132) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/12-intent-shaped-tools/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
shipped
```

</details>

## Experiment

Add more record fields. Does the purpose-specific tool expose them?

Record your prediction, the observed change and one limitation of the example.
