# 145 · Lethal trifecta

[Indirect injection](../../../10-evals-and-guardrails/09-indirect-injection/docs/en.md) · [Phase index](../../) · [Tool composition risk](../../../10-evals-and-guardrails/11-tool-composition-risk/docs/en.md)

## The idea

Combining all three creates a disclosure risk. Remove an unnecessary capability or isolate it.

| Start | Operation | Outcome |
| --- | --- | --- |
| Private data | Untrusted content | Outbound channel |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#145) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/10-lethal-trifecta/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
True
False
```

</details>

## Experiment

Remove outbound access. Which combination raises the warning?

Record your prediction, the observed change and one limitation of the example.
