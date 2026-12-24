# 046 · Few-shot prompts

[Ollama local models](../../../03-tool-calling/15-ollama-local-models/docs/en.md) · [Phase index](../../) · [Context engineering](../../../04-context-memory-rag/02-context-engineering/docs/en.md)

## The idea

Examples in the prompt demonstrate the desired task and answer format without updating weights.

| Start | Operation | Outcome |
| --- | --- | --- |
| Two labeled tickets | Add new ticket | Predicted label |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#46) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/01-few-shot-prompts/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
card declined -> billing
cannot sign in -> access
password reset -> ?
```

</details>

## Experiment

Remove one demonstration. Which class no longer has an example?

Record your prediction, the observed change and one limitation of the example.
