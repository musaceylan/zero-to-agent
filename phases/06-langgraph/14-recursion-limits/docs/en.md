# 089 · Recursion limits

[Trace streaming](../../../06-langgraph/13-trace-streaming/docs/en.md) · [Phase index](../../) · [30-run reliability test](../../../06-langgraph/15-30-run-reliability-test/docs/en.md)

## The idea

A graph step cap bounds runaway execution. Handle the limit and inspect the missing stop condition.

| Start | Operation | Outcome |
| --- | --- | --- |
| Cycle repeats | Step limit hit | Controlled failure |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#89) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/14-recursion-limits/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
b
a
b
a
limit reached
```

</details>

## Experiment

Add an exit condition. What prevents an infinite cycle?

Record your prediction, the observed change and one limitation of the example.
