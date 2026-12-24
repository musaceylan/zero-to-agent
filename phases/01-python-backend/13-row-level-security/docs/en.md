# 013 · Row-level security

[Linux & terminal](../../../01-python-backend/12-linux-terminal/docs/en.md) · [Phase index](../../) · [Auth, quotas & rate limits](../../../01-python-backend/14-auth-quotas-rate-limits/docs/en.md)

## The idea

A row policy can restrict which records a nonprivileged database role may access.

| Start | Operation | Outcome |
| --- | --- | --- |
| Tenant A reads | Database policy | A’s rows |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#13) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/13-row-level-security/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[7]
```

</details>

## Experiment

Switch tenants. Why would filtering only in application code be insufficient for actual database enforcement?

Record your prediction, the observed change and one limitation of the example.
