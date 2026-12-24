# 018 · Indic token cost

[Tokenization](../../../02-llm-internals/02-tokenization/docs/en.md) · [Phase index](../../) · [Embeddings](../../../02-llm-internals/04-embeddings/docs/en.md)

## The idea

Tokenizers can divide Indic scripts differently. Measure representative prompts before estimating cost.

| Start | Operation | Outcome |
| --- | --- | --- |
| नमस्ते | Count token IDs | Budget by model |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#18) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/03-indic-token-cost/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
hello 5 5
नमस्ते 6 18
```

</details>

## Experiment

Compare byte and code point counts. Why can't either reliably predict a model's bill?

Record your prediction, the observed change and one limitation of the example.
