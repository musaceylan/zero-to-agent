# 134 · Versioning & publishing

[Remote MCP servers](../../../09-mcp/13-remote-mcp-servers/docs/en.md) · [Phase index](../../) · [Tool poisoning](../../../09-mcp/15-tool-poisoning/docs/en.md)

## The idea

Document changes to arguments and results so clients can migrate before old contracts disappear.

| Start | Operation | Outcome |
| --- | --- | --- |
| Schema v1 | Test compatibility | Release v2 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#134) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/14-versioning-publishing/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
new obligations ['tenant']
```

</details>

## Experiment

Make the new field optional. Would old calls still pass the required-field check?

Record your prediction, the observed change and one limitation of the example.
