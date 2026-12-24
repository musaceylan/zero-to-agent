# 121 · MCP and N × M

[System measurement](../../../08-multi-agent/15-system-measurement/docs/en.md) · [Phase index](../../) · [Host, client & server](../../../09-mcp/02-host-client-server/docs/en.md)

## The idea

In an idealized integration map, a common interface replaces twelve bespoke pairings with seven implementations.

| Start | Operation | Outcome |
| --- | --- | --- |
| 3 apps × 4 services | Shared protocol | 3 + 4 adapters |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#121) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/01-mcp-and-n-m/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
direct 12 shared 7
```

</details>

## Experiment

Set apps to one. Does standardizing still reduce the number of adapters?

Record your prediction, the observed change and one limitation of the example.
