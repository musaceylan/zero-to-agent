# 017 · Tokenization

[Next-token prediction](../../../02-llm-internals/01-next-token-prediction/docs/en.md) · [Phase index](../../) · [Indic token cost](../../../02-llm-internals/03-indic-token-cost/docs/en.md)

## The idea

A tokenizer maps text fragments to IDs. The precise split depends on its vocabulary.

| Start | Operation | Outcome |
| --- | --- | --- |
| unhelpful | Split into pieces | un · help · ful |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#17) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/02-tokenization/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
un
help
ful
```

</details>

## Experiment

Add helpful to the vocabulary. How does greedy longest-match change?

Record your prediction, the observed change and one limitation of the example.
