# 021 · Bi- vs cross-encoders

[Cosine similarity](../../../02-llm-internals/05-cosine-similarity/docs/en.md) · [Phase index](../../) · [Self-attention](../../../02-llm-internals/07-self-attention/docs/en.md)

## The idea

A bi-encoder enables precomputed search. A cross-encoder reads each shortlisted pair together.

| Start | Operation | Outcome |
| --- | --- | --- |
| 1,000 documents | Separate vectors | Jointly score top 10 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#21) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/06-bi-vs-cross-encoders/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
pair to rerank password reset reset password
pair to rerank password reset reset phone
```

</details>

## Experiment

Increase the shortlist to three. How many expensive pair comparisons become necessary?

Record your prediction, the observed change and one limitation of the example.
