# 142 · Arize Phoenix

[OpenTelemetry traces](../../../10-evals-and-guardrails/06-opentelemetry-traces/docs/en.md) · [Phase index](../../) · [Prompt injection](../../../10-evals-and-guardrails/08-prompt-injection/docs/en.md)

## The idea

Phoenix helps inspect recorded model and tool operations to investigate a problematic run.

| Start | Operation | Outcome |
| --- | --- | --- |
| Agent traces | Inspect slow span | Find bottleneck |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#142) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/07-arize-phoenix/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
retrieval
```

</details>

## Experiment

Add an even slower generation span. Which operation would you inspect in Phoenix?

Record your prediction, the observed change and one limitation of the example.
