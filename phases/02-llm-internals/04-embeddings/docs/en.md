# 019 · Embeddings

[Indic token cost](../../../02-llm-internals/03-indic-token-cost/docs/en.md) · [Phase index](../../) · [Cosine similarity](../../../02-llm-internals/05-cosine-similarity/docs/en.md)

## The idea

A learned vector lets you search for related phrases such as “login failure”.

| Start | Operation | Outcome |
| --- | --- | --- |
| “Cannot sign in” | Encode meaning | [.2, .8, …] |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#19) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/04-embeddings/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[1, 1]
[1, 0]
```

</details>

## Experiment

Add reset to the vocabulary. Which sentences move in this count-based representation?

Record your prediction, the observed change and one limitation of the example.
