# 006 · PostgreSQL

[SQL](../../../01-python-backend/05-sql/docs/en.md) · [Phase index](../../) · [REST APIs & JSON](../../../01-python-backend/07-rest-apis-json/docs/en.md)

## The idea

Commit related writes together so a failure can roll back the entire change.

| Start | Operation | Outcome |
| --- | --- | --- |
| Ticket + audit log | One transaction | Both or neither |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#6) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/06-postgresql/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
rolled back
0
```

</details>

## Experiment

Remove the exception and compare the row count. SQLite stands in for PostgreSQL here.

Record your prediction, the observed change and one limitation of the example.
