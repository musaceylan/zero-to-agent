# 023 · Transformer

[Self-attention](../../../02-llm-internals/07-self-attention/docs/en.md) · [Phase index](../../) · [KV cache](../../../02-llm-internals/09-kv-cache/docs/en.md)

## The idea

Stacked layers mix information across positions and then transform each position individually.

| Start | Operation | Outcome |
| --- | --- | --- |
| Token vectors | Attention + feedforward | Updated vectors |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#23) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/08-transformer/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
4.0
10.0
8.0
```

</details>

## Experiment

Remove the residual addition. What information is lost in this toy causal block?

Record your prediction, the observed change and one limitation of the example.
