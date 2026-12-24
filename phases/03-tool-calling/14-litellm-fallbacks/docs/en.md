# 044 · LiteLLM fallbacks

[Prompt caching](../../../03-tool-calling/13-prompt-caching/docs/en.md) · [Phase index](../../) · [Ollama local models](../../../03-tool-calling/15-ollama-local-models/docs/en.md)

## The idea

A proxy can switch to an allowed alternative. Check its capabilities and data permissions first.

| Start | Operation | Outcome |
| --- | --- | --- |
| Primary unavailable | Apply routing policy | Backup model |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#44) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/14-litellm-fallbacks/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
backup
```

</details>

## Experiment

Remove the backup from the permitted set. Does routing still succeed?

Record your prediction, the observed change and one limitation of the example.
