# 147 · Least privilege

[Tool composition risk](../../../10-evals-and-guardrails/11-tool-composition-risk/docs/en.md) · [Phase index](../../) · [Sandboxing & egress](../../../10-evals-and-guardrails/13-sandboxing-egress/docs/en.md)

## The idea

Give each component the minimum permissions required for its current job.

| Start | Operation | Outcome |
| --- | --- | --- |
| Summary task | Grant read access | Writes unavailable |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#147) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/12-least-privilege/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['read']
```

</details>

## Experiment

Add a permission to the role. What should a summary job keep?

Record your prediction, the observed change and one limitation of the example.
