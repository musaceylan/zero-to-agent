# 146 · Tool composition risk

[Lethal trifecta](../../../10-evals-and-guardrails/10-lethal-trifecta/docs/en.md) · [Phase index](../../) · [Least privilege](../../../10-evals-and-guardrails/12-least-privilege/docs/en.md)

## The idea

Review allowed sequences of actions because two individually useful tools can jointly expose data.

| Start | Operation | Outcome |
| --- | --- | --- |
| Read records | Combine with sending | Disclosure risk |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#146) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/11-tool-composition-risk/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
review required True
```

</details>

## Experiment

Remove one tool. Why inspect capabilities in combination?

Record your prediction, the observed change and one limitation of the example.
