# 115 · Reducers

[Merging parallel work](../../../08-multi-agent/09-merging-parallel-work/docs/en.md) · [Phase index](../../) · [Conflict-safe merges](../../../08-multi-agent/11-conflict-safe-merges/docs/en.md)

## The idea

A reducer defines how updates to a shared field combine instead of overwriting one another.

| Start | Operation | Outcome |
| --- | --- | --- |
| [A] and [B] | Concatenate lists | [A, B] |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#115) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/10-reducers/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['A', 'B']
```

</details>

## Experiment

Reverse the updates. Is this reducer commutative?

Record your prediction, the observed change and one limitation of the example.
