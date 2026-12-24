# 070 · Silent failures

[Repeated calls](../../../05-agent-loop/09-repeated-calls/docs/en.md) · [Phase index](../../) · [Wandering without progress](../../../05-agent-loop/11-wandering-without-progress/docs/en.md)

## The idea

A successful transport status can carry a business error. Verify the intended change.

| Start | Operation | Outcome |
| --- | --- | --- |
| HTTP success | Inspect result body | Write failed |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#70) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/10-silent-failures/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
False
```

</details>

## Experiment

Set updated to one. Is transport success enough?

Record your prediction, the observed change and one limitation of the example.
