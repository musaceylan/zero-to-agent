# 090 · 30-run reliability test

[Recursion limits](../../../06-langgraph/14-recursion-limits/docs/en.md) · [Phase index](../../) · [Autonomy levels](../../../07-agentic-patterns/01-autonomy-levels/docs/en.md)

## The idea

Repeat under recorded conditions and inspect the three failures. A small sample leaves uncertainty.

| Start | Operation | Outcome |
| --- | --- | --- |
| Same task × 30 | 27 verified successes | 90% observed |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#90) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/15-30-run-reliability-test/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
27 of 30
```

</details>

## Experiment

Count every fifth trial as a failure. What can synthetic trials establish?

Record your prediction, the observed change and one limitation of the example.
