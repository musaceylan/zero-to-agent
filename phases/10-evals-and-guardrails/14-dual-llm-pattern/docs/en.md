# 149 · Dual-LLM pattern

[Sandboxing & egress](../../../10-evals-and-guardrails/13-sandboxing-egress/docs/en.md) · [Phase index](../../) · [Red teaming](../../../10-evals-and-guardrails/15-red-teaming/docs/en.md)

## The idea

Keep untrusted text away from the component holding tools. Validate the limited data passed between them.

| Start | Operation | Outcome |
| --- | --- | --- |
| Isolated reader | Validated fields | Privileged planner |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#149) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/14-dual-llm-pattern/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'state': 'open'}
```

</details>

## Experiment

Add a free-text field. What crosses the boundary between reader and planner?

Record your prediction, the observed change and one limitation of the example.
