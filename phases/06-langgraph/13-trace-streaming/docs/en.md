# 088 · Trace streaming

[Idempotency on resume](../../../06-langgraph/12-idempotency-on-resume/docs/en.md) · [Phase index](../../) · [Recursion limits](../../../06-langgraph/14-recursion-limits/docs/en.md)

## The idea

Stream selected graph events to show progress without exposing sensitive state.

| Start | Operation | Outcome |
| --- | --- | --- |
| Nodes execute | Emit updates | Live timeline |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#88) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/13-trace-streaming/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'seq': 0, 'node': 'read'}
{'seq': 1, 'node': 'review'}
{'seq': 2, 'node': 'finish'}
```

</details>

## Experiment

Consume only the first event. How does lazy iteration help?

Record your prediction, the observed change and one limitation of the example.
