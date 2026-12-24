# 131 · Tenant scoping

[MCP client in an agent](../../../09-mcp/10-mcp-client-in-an-agent/docs/en.md) · [Phase index](../../) · [Intent-shaped tools](../../../09-mcp/12-intent-shaped-tools/docs/en.md)

## The idea

Derive tenant context from authenticated identity and enforce it on each resource access.

| Start | Operation | Outcome |
| --- | --- | --- |
| Caller from A | Filter by identity | Only A’s records |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#131) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/11-tenant-scoping/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
open
```

</details>

## Experiment

Request tenant B's ticket as A. Why derive tenant identity outside model input?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[Expose a narrow lookup tool](../../../../projects/ticket-mcp/) includes a diagram, a worked scenario and interview questions.
