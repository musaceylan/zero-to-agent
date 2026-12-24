# 039 · One tool, two providers

[Tool-calling loop](../../../03-tool-calling/08-tool-calling-loop/docs/en.md) · [Phase index](../../) · [Retries & backoff](../../../03-tool-calling/10-retries-backoff/docs/en.md)

## The idea

Adapters translate provider-specific calls into the same internal function and translate results back.

| Start | Operation | Outcome |
| --- | --- | --- |
| Two API formats | Normalize arguments | One handler |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#39) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/09-one-tool-two-providers/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
lookup 7
lookup 7
```

</details>

## Experiment

Change the second provider’s argument. Which value reaches the common handler?

Record your prediction, the observed change and one limitation of the example.
