# 086 · Resume authorization

[Human in the loop](../../../06-langgraph/10-human-in-the-loop/docs/en.md) · [Phase index](../../) · [Idempotency on resume](../../../06-langgraph/12-idempotency-on-resume/docs/en.md)

## The idea

A thread identifier locates state. The application must separately check who can resume it.

| Start | Operation | Outcome |
| --- | --- | --- |
| Resume request | Check thread access | Allow owner |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#86) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/11-resume-authorization/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
False
```

</details>

## Experiment

Switch the caller to the owner. Why is the thread ID insufficient?

Record your prediction, the observed change and one limitation of the example.
