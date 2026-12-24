# 025 · Mixture of experts

[KV cache](../../../02-llm-internals/09-kv-cache/docs/en.md) · [Phase index](../../) · [Temperature](../../../02-llm-internals/11-temperature/docs/en.md)

## The idea

A sparse layer activates a subset of specialist networks for each token.

| Start | Operation | Outcome |
| --- | --- | --- |
| One token | Router selects 2 of 8 | Combine outputs |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#25) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/10-mixture-of-experts/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
5.5556
```

</details>

## Experiment

Route to one expert. Which activation disappears?

Record your prediction, the observed change and one limitation of the example.
