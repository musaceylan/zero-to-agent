# 015 · Idempotency keys

[Auth, quotas & rate limits](../../../01-python-backend/14-auth-quotas-rate-limits/docs/en.md) · [Phase index](../../) · [Next-token prediction](../../../02-llm-internals/01-next-token-prediction/docs/en.md)

## The idea

A service can record a key and its result atomically so a retry returns the existing ticket.

| Start | Operation | Outcome |
| --- | --- | --- |
| Two POSTs | Same operation key | One ticket |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#15) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/15-idempotency-keys/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
ticket 1
ticket 1
```

</details>

## Experiment

Use a fresh key for the second call. How many tickets are now created?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[One ticket despite retries](../../../../projects/ticket-inbox/) includes a diagram, a worked scenario and interview questions.
