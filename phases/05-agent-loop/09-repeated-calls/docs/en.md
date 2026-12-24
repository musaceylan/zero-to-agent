# 069 · Repeated calls

[Step & cost limits](../../../05-agent-loop/08-step-cost-limits/docs/en.md) · [Phase index](../../) · [Silent failures](../../../05-agent-loop/10-silent-failures/docs/en.md)

## The idea

Repeated identical calls with unchanged results suggest the agent is stuck.

| Start | Operation | Outcome |
| --- | --- | --- |
| A → A → A | Compare arguments | Break cycle |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#69) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/09-repeated-calls/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
repeat ('lookup', 7)
```

</details>

## Experiment

Change the second ID. Why compare arguments too?

Record your prediction, the observed change and one limitation of the example.
