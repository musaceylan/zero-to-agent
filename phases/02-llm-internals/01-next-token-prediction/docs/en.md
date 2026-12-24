# 016 · Next-token prediction

[Idempotency keys](../../../01-python-backend/15-idempotency-keys/docs/en.md) · [Phase index](../../) · [Tokenization](../../../02-llm-internals/02-tokenization/docs/en.md)

## The idea

A language model assigns probabilities to continuations. The example probability is illustrative.

| Start | Operation | Outcome |
| --- | --- | --- |
| The sky is | Score next tokens | blue · 62% |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#16) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/01-next-token-prediction/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
blue 0.667
clear 0.333
```

</details>

## Experiment

Add a third blue continuation. How does its empirical frequency change?

Record your prediction, the observed change and one limitation of the example.
