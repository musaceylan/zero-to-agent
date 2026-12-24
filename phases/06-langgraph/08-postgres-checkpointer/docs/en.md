# 083 · Postgres checkpointer

[Verification node](../../../06-langgraph/07-verification-node/docs/en.md) · [Phase index](../../) · [Checkpoint & resume](../../../06-langgraph/09-checkpoint-resume/docs/en.md)

## The idea

A database-backed checkpointer keeps graph state available across process restarts.

| Start | Operation | Outcome |
| --- | --- | --- |
| Thread state | Persist snapshot | Durable checkpoint |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#83) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/08-postgres-checkpointer/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'step': 2}
```

</details>

## Experiment

Modify the live state after checkpointing. What did this in-memory stand-in preserve?

Record your prediction, the observed change and one limitation of the example.
