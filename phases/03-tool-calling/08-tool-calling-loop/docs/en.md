# 038 · Tool-calling loop

[Tool schemas](../../../03-tool-calling/07-tool-schemas/docs/en.md) · [Phase index](../../) · [One tool, two providers](../../../03-tool-calling/09-one-tool-two-providers/docs/en.md)

## The idea

Send the lookup result back with the matching call ID so the model can finish or request another step.

| Start | Operation | Outcome |
| --- | --- | --- |
| Model requests ID 7 | Return tool result | Model answers |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#38) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/08-tool-calling-loop/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
b closed
a open
```

</details>

## Experiment

Try two call IDs. Why match results by ID rather than order?

Record your prediction, the observed change and one limitation of the example.
