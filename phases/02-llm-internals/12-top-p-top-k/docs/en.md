# 027 · Top-p & top-k

[Temperature](../../../02-llm-internals/11-temperature/docs/en.md) · [Phase index](../../) · [SFT, RLHF & DPO](../../../02-llm-internals/13-sft-rlhf-dpo/docs/en.md)

## The idea

Top-p accumulates probability mass. Top-k keeps a fixed count. Here they agree.

| Start | Operation | Outcome |
| --- | --- | --- |
| .6 · .3 · .1 | p = .8 or k = 2 | Keep .6 and .3 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#27) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/12-top-p-top-k/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
top-p [0.6, 0.3] top-k [0.6, 0.3]
```

</details>

## Experiment

Raise p to 0.95. Does the nucleus still match the top two?

Record your prediction, the observed change and one limitation of the example.
