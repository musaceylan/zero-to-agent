# 124 · Resources

[MCP tools](../../../09-mcp/03-mcp-tools/docs/en.md) · [Phase index](../../) · [Prompts](../../../09-mcp/05-prompts/docs/en.md)

## The idea

Resources expose addressable information that an application can bring into context.

| Start | Operation | Outcome |
| --- | --- | --- |
| Document URI | resources/read | Document content |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#124) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/04-resources/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
pairing fix
```

</details>

## Experiment

Change the URI to a missing resource. What should the caller receive?

Record your prediction, the observed change and one limitation of the example.
