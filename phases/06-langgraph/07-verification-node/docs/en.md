# 082 · Verification node

[Controls node](../../../06-langgraph/06-controls-node/docs/en.md) · [Phase index](../../) · [Postgres checkpointer](../../../06-langgraph/08-postgres-checkpointer/docs/en.md)

## The idea

A custom verification step routes unsupported answers back for more evidence.

| Start | Operation | Outcome |
| --- | --- | --- |
| Draft response | Check citations | Finish or revise |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#82) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/07-verification-node/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
revise
```

</details>

## Experiment

Add source 9 to the evidence. Is checking identifiers enough to prove a claim?

Record your prediction, the observed change and one limitation of the example.
