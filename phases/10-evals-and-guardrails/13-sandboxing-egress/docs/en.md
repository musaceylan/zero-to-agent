# 148 · Sandboxing & egress

[Least privilege](../../../10-evals-and-guardrails/12-least-privilege/docs/en.md) · [Phase index](../../) · [Dual-LLM pattern](../../../10-evals-and-guardrails/14-dual-llm-pattern/docs/en.md)

## The idea

Limit filesystem access and outbound connections separately to contain unintended effects.

| Start | Operation | Outcome |
| --- | --- | --- |
| Isolated process | Network allowlist | Blocked destination |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#148) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/13-sandboxing-egress/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
True False
```

</details>

## Experiment

Disable network access while keeping file reads. Which permission is independent?

Record your prediction, the observed change and one limitation of the example.
