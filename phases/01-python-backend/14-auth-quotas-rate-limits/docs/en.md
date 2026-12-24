# 014 · Auth, quotas & rate limits

[Row-level security](../../../01-python-backend/13-row-level-security/docs/en.md) · [Phase index](../../) · [Idempotency keys](../../../01-python-backend/15-idempotency-keys/docs/en.md)

## The idea

Authentication establishes identity. A quota caps total use while a rate limit controls bursts.

| Start | Operation | Outcome |
| --- | --- | --- |
| API request | Check caller and usage | Accept or limit |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#14) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/14-auth-quotas-rate-limits/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
wait
```

</details>

## Experiment

Raise the burst limit to four. Does the request now pass?

Record your prediction, the observed change and one limitation of the example.
