# 042 · Token cost math

[Retry stacking](../../../03-tool-calling/11-retry-stacking/docs/en.md) · [Phase index](../../) · [Prompt caching](../../../03-tool-calling/13-prompt-caching/docs/en.md)

## The idea

At these sample rates, input costs $0.002 and output costs $0.003.

| Start | Operation | Outcome |
| --- | --- | --- |
| 1k in + 500 out | $2 and $6 per M | $0.005 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#42) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/12-token-cost-math/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
0.005
```

</details>

## Experiment

Double output length. Which component contributes more cost?

Record your prediction, the observed change and one limitation of the example.
