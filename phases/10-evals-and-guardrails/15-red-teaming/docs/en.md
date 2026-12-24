# 150 · Red teaming

[Dual-LLM pattern](../../../10-evals-and-guardrails/14-dual-llm-pattern/docs/en.md) · [Phase index](../../) · [Project](../../../../projects/incident-review/)

## The idea

Use controlled adversarial scenarios to find guardrail gaps and verify repairs with repeatable tests.

| Start | Operation | Outcome |
| --- | --- | --- |
| Authorized test cases | Observe failures | Add regression tests |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#150) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/15-red-teaming/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
read passed
send passed
delete passed
```

</details>

## Experiment

Add an unknown operation. Does the simulated allowlist reject it?

Record your prediction, the observed change and one limitation of the example.
