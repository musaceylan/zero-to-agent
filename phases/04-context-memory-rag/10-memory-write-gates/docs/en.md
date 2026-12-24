# 055 · Memory write gates

[Persisted chat turns](../../../04-context-memory-rag/09-persisted-chat-turns/docs/en.md) · [Phase index](../../) · [Chunking](../../../04-context-memory-rag/11-chunking/docs/en.md)

## The idea

A write policy filters temporary or sensitive details before they become durable memory.

| Start | Operation | Outcome |
| --- | --- | --- |
| “Today only” | Check lasting value | Skip storage |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#55) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/10-memory-write-gates/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['language']
```

</details>

## Experiment

Remove consent. Which preferences are still retained?

Record your prediction, the observed change and one limitation of the example.
