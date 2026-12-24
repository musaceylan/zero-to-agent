# 022 · Self-attention

[Bi- vs cross-encoders](../../../02-llm-internals/06-bi-vs-cross-encoders/docs/en.md) · [Phase index](../../) · [Transformer](../../../02-llm-internals/08-transformer/docs/en.md)

## The idea

A query scores available keys and uses the resulting weights to combine value vectors.

| Start | Operation | Outcome |
| --- | --- | --- |
| “it” in a sentence | Weight earlier tokens | Contextual vector |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#22) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/07-self-attention/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
7.848
```

</details>

## Experiment

Increase the second key. Which value receives more attention in this scalar head?

Record your prediction, the observed change and one limitation of the example.
