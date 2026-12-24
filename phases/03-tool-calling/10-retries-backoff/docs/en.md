# 040 · Retries & backoff

[One tool, two providers](../../../03-tool-calling/09-one-tool-two-providers/docs/en.md) · [Phase index](../../) · [Retry stacking](../../../03-tool-calling/11-retry-stacking/docs/en.md)

## The idea

Space out safe retries, add random jitter and respect the server’s retry guidance.

| Start | Operation | Outcome |
| --- | --- | --- |
| Temporary overload | Wait 1s, 2s, 4s | Retry or stop |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#40) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/10-retries-backoff/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
delay 1
delay 2
delay 4
delay 8
delay 8
```

</details>

## Experiment

Set the cap to 3 seconds. When does growth stop?

Record your prediction, the observed change and one limitation of the example.
