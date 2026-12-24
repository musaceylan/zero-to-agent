# 105 · pass^k reliability

[Progress files](../../../07-agentic-patterns/14-progress-files/docs/en.md) · [Phase index](../../) · [When to split agents](../../../08-multi-agent/01-when-to-split-agents/docs/en.md)

## The idea

For independent trials with constant success probability, pass^3 is 0.9 cubed. One success alone is insufficient.

| Start | Operation | Outcome |
| --- | --- | --- |
| 90% per trial | All 3 must pass | 72.9% |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#105) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/15-pass-k-reliability/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
all 0.729 any 0.999
```

</details>

## Experiment

Increase the number of trials. Distinguish all successes from at least one.

Record your prediction, the observed change and one limitation of the example.
