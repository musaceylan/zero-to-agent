# 047 · Context engineering

[Few-shot prompts](../../../04-context-memory-rag/01-few-shot-prompts/docs/en.md) · [Phase index](../../) · [Token budgeting](../../../04-context-memory-rag/03-token-budgeting/docs/en.md)

## The idea

Choose what the model sees for this decision, including instructions, facts and tool results.

| Start | Operation | Outcome |
| --- | --- | --- |
| History + documents | Select useful evidence | Focused prompt |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#47) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/02-context-engineering/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['answer with evidence', 'pairing']
```

</details>

## Experiment

Add a billing document. Should it enter a connectivity prompt?

Record your prediction, the observed change and one limitation of the example.
