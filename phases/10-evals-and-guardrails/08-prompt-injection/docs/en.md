# 143 · Prompt injection

[Arize Phoenix](../../../10-evals-and-guardrails/07-arize-phoenix/docs/en.md) · [Phase index](../../) · [Indirect injection](../../../10-evals-and-guardrails/09-indirect-injection/docs/en.md)

## The idea

A request can conflict with application rules. Enforce permissions outside model-generated text.

| Start | Operation | Outcome |
| --- | --- | --- |
| User instruction | Check action policy | Deny forbidden call |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#143) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/08-prompt-injection/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
deny
```

</details>

## Experiment

Change the requested operation to read. Where is the policy enforced?

Record your prediction, the observed change and one limitation of the example.
