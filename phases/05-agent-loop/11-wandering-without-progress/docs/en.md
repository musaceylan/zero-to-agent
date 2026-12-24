# 071 · Wandering without progress

[Silent failures](../../../05-agent-loop/10-silent-failures/docs/en.md) · [Phase index](../../) · [Compounding errors](../../../05-agent-loop/12-compounding-errors/docs/en.md)

## The idea

Different actions can still lead nowhere. Measure whether any task requirement moved forward.

| Start | Operation | Outcome |
| --- | --- | --- |
| Search A, B, C | No new evidence | Reassess goal |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#71) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/11-wandering-without-progress/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
A 1
B 0
C 0
```

</details>

## Experiment

Add evidence to the third result. Did three different actions produce three new facts?

Record your prediction, the observed change and one limitation of the example.
