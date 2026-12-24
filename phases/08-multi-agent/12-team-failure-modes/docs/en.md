# 117 · Team failure modes

[Conflict-safe merges](../../../08-multi-agent/11-conflict-safe-merges/docs/en.md) · [Phase index](../../) · [Handoff guardrails](../../../08-multi-agent/13-handoff-guardrails/docs/en.md)

## The idea

Unclear ownership can cause endless transfers. Assign one accountable owner and limit hops.

| Start | Operation | Outcome |
| --- | --- | --- |
| A delegates to B | B returns to A | Handoff loop |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#117) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/12-team-failure-modes/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
cycle
```

</details>

## Experiment

Route B to finish. What prevents a delegation cycle?

Record your prediction, the observed change and one limitation of the example.
