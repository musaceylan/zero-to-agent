# 026 · Temperature

[Mixture of experts](../../../02-llm-internals/10-mixture-of-experts/docs/en.md) · [Phase index](../../) · [Top-p & top-k](../../../02-llm-internals/12-top-p-top-k/docs/en.md)

## The idea

Lower positive temperature widens score differences before softmax, favoring likely tokens.

| Start | Operation | Outcome |
| --- | --- | --- |
| Scores 2 and 1 | Divide by T = 0.5 | Scores 4 and 2 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#26) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/11-temperature/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[0.8808, 0.1192]
```

</details>

## Experiment

Try temperature 2. Which token gains probability? Why subtract the maximum?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[From logits to sampled words](../../../../projects/sampler/) includes a diagram, a worked scenario and interview questions.
