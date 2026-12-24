# 037 · Tool schemas

[Tool calling](../../../03-tool-calling/06-tool-calling/docs/en.md) · [Phase index](../../) · [Tool-calling loop](../../../03-tool-calling/08-tool-calling-loop/docs/en.md)

## The idea

A schema describes accepted arguments so callers know which fields to supply.

| Start | Operation | Outcome |
| --- | --- | --- |
| lookup_ticket | Require integer ID | Valid call shape |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#37) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/07-tool-schemas/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
missing ['id']
```

</details>

## Experiment

Add a required field. What must the caller supply?

Record your prediction, the observed change and one limitation of the example.
