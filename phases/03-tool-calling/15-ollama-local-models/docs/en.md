# 045 · Ollama local models

[LiteLLM fallbacks](../../../03-tool-calling/14-litellm-fallbacks/docs/en.md) · [Phase index](../../) · [Few-shot prompts](../../../04-context-memory-rag/01-few-shot-prompts/docs/en.md)

## The idea

A downloaded model can run on your machine. Memory capacity limits which models fit.

| Start | Operation | Outcome |
| --- | --- | --- |
| Local application | Ollama runtime | Local generation |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#45) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/15-ollama-local-models/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
GiB excluding cache and runtime 3.73
```

</details>

## Experiment

Set memory to 4 GiB. Why is the weight estimate only a lower bound?

Record your prediction, the observed change and one limitation of the example.
