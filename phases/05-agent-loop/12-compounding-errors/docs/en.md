# 072 · Compounding errors

[Wandering without progress](../../../05-agent-loop/11-wandering-without-progress/docs/en.md) · [Phase index](../../) · [Stall detection](../../../05-agent-loop/13-stall-detection/docs/en.md)

## The idea

If each step succeeds 90% of the time given prior success, the complete chain succeeds less often.

| Start | Operation | Outcome |
| --- | --- | --- |
| 3 dependent steps | .9 × .9 × .9 | 72.9% all correct |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#72) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/12-compounding-errors/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
0.729
```

</details>

## Experiment

Append a fourth conditional success probability. Can the chain become more reliable?

Record your prediction, the observed change and one limitation of the example.
