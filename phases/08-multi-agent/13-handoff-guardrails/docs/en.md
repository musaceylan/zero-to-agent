# 118 · Handoff guardrails

[Team failure modes](../../../08-multi-agent/12-team-failure-modes/docs/en.md) · [Phase index](../../) · [Safe resumption](../../../08-multi-agent/14-safe-resumption/docs/en.md)

## The idea

Enforce permissions at the receiving boundary so delegation cannot expand authority.

| Start | Operation | Outcome |
| --- | --- | --- |
| Read-only task | Transfer constraints | Still read-only |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#118) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/13-handoff-guardrails/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['read']
```

</details>

## Experiment

Give the receiver extra rights. Which permissions survive delegation?

Record your prediction, the observed change and one limitation of the example.
