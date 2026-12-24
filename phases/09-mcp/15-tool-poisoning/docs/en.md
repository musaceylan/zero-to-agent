# 135 · Tool poisoning

[Versioning & publishing](../../../09-mcp/14-versioning-publishing/docs/en.md) · [Phase index](../../) · [Golden datasets](../../../10-evals-and-guardrails/01-golden-datasets/docs/en.md)

## The idea

Treat tool descriptions as untrusted input. Review unexpected instructions before enabling a tool.

| Start | Operation | Outcome |
| --- | --- | --- |
| Changed description | Review metadata | Quarantine change |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#135) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/09-mcp/15-tool-poisoning/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['lookup']
```

</details>

## Experiment

Change the description but preserve the name. When should a reviewer intervene?

Record your prediction, the observed change and one limitation of the example.
