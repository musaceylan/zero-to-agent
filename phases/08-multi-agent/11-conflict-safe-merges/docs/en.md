# 116 · Conflict-safe merges

[Reducers](../../../08-multi-agent/10-reducers/docs/en.md) · [Phase index](../../) · [Team failure modes](../../../08-multi-agent/12-team-failure-modes/docs/en.md)

## The idea

Reject a write based on an outdated version so it cannot silently erase newer work.

| Start | Operation | Outcome |
| --- | --- | --- |
| Two edits to v1 | Check version | Review stale edit |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#116) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/11-conflict-safe-merges/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
saved
conflict
```

</details>

## Experiment

Refresh the version before the second update. Is a stale write still rejected?

Record your prediction, the observed change and one limitation of the example.
