# 133 · Remote MCP servers

[Intent-shaped tools](../../../09-mcp/12-intent-shaped-tools/docs/en.md) · [Phase index](../../) · [Versioning & publishing](../../../09-mcp/14-versioning-publishing/docs/en.md)

## The idea

A network service introduces a trust boundary. Control which data may leave the host.

| Start | Operation | Outcome |
| --- | --- | --- |
| Host | Authenticated HTTPS | Remote service |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#133) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/13-remote-mcp-servers/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['local']
```

</details>

## Experiment

Remove the remote service from the registry. Should data leave the host?

Record your prediction, the observed change and one limitation of the example.
