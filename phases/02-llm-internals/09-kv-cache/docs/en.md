# 024 · KV cache

[Transformer](../../../02-llm-internals/08-transformer/docs/en.md) · [Phase index](../../) · [Mixture of experts](../../../02-llm-internals/10-mixture-of-experts/docs/en.md)

## The idea

During decoding, saved attention tensors reduce repeated computation at the cost of memory.

| Start | Operation | Outcome |
| --- | --- | --- |
| Existing prefix | Reuse keys and values | Compute new token |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#24) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/09-kv-cache/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
full recomputation 15
cached projections 5
```

</details>

## Experiment

Double the sequence length. How many key projections are saved? Attention still reads the prefix.

Record your prediction, the observed change and one limitation of the example.
