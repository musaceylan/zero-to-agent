# 128 · OAuth & token checks

[Streamable HTTP](../../../09-mcp/07-streamable-http/docs/en.md) · [Phase index](../../) · [Building an MCP server](../../../09-mcp/09-building-an-mcp-server/docs/en.md)

## The idea

The service checks that the credential is valid for this resource and permits the requested operation.

| Start | Operation | Outcome |
| --- | --- | --- |
| Access token | Validate audience | Check scope |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#128) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/08-oauth-token-checks/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
True
```

</details>

## Experiment

Change the audience. Assume a trusted verifier has already validated the token. Why check scope too?

Record your prediction, the observed change and one limitation of the example.
