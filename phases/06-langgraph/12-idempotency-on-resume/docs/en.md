# 087 · Idempotency on resume

[Resume authorization](../../../06-langgraph/11-resume-authorization/docs/en.md) · [Phase index](../../) · [Trace streaming](../../../06-langgraph/13-trace-streaming/docs/en.md)

## The idea

Persist a stable operation ID before sending and use a destination that deduplicates by that ID.

| Start | Operation | Outcome |
| --- | --- | --- |
| Node replays | Reuse write key | No duplicate send |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#87) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/12-idempotency-on-resume/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
receipt 1
receipt 1
```

</details>

## Experiment

Generate a different key on replay. How many sends occur?

Record your prediction, the observed change and one limitation of the example.
