# 114 · Merging parallel work

[Parallel fan-out](../../../08-multi-agent/08-parallel-fan-out/docs/en.md) · [Phase index](../../) · [Reducers](../../../08-multi-agent/10-reducers/docs/en.md)

## The idea

Deduplicate repeated evidence and surface disagreements before writing the conclusion.

| Start | Operation | Outcome |
| --- | --- | --- |
| Three reports | Group by source | Unified answer |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#114) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/09-merging-parallel-work/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['4.2', '4.3']
```

</details>

## Experiment

Change one worker's answer. Why preserve disagreement?

Record your prediction, the observed change and one limitation of the example.
