# 041 · Retry stacking

[Retries & backoff](../../../03-tool-calling/10-retries-backoff/docs/en.md) · [Phase index](../../) · [Token cost math](../../../03-tool-calling/12-token-cost-math/docs/en.md)

## The idea

Nested retry policies multiply traffic. Coordinate them under one attempt budget.

| Start | Operation | Outcome |
| --- | --- | --- |
| 3 outer attempts | 3 inner attempts | Up to 9 calls |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#41) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/11-retry-stacking/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
9
```

</details>

## Experiment

Disable inner retries. What is the new maximum call count?

Record your prediction, the observed change and one limitation of the example.
