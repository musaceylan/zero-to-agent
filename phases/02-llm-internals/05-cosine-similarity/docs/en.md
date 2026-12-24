# 020 · Cosine similarity

[Embeddings](../../../02-llm-internals/04-embeddings/docs/en.md) · [Phase index](../../) · [Bi- vs cross-encoders](../../../02-llm-internals/06-bi-vs-cross-encoders/docs/en.md)

## The idea

The dot product divided by both lengths gives one for vectors pointing the same way.

| Start | Operation | Outcome |
| --- | --- | --- |
| [1,0] and [2,0] | Compare directions | 1.0 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#20) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/05-cosine-similarity/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
1.0
```

</details>

## Experiment

Rotate the second vector to (0, 2). What happens to the cosine?

Record your prediction, the observed change and one limitation of the example.
