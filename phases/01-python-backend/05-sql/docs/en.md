# 005 · SQL

[Pydantic](../../../01-python-backend/04-pydantic/docs/en.md) · [Phase index](../../) · [PostgreSQL](../../../01-python-backend/06-postgresql/docs/en.md)

## The idea

A WHERE clause filters rows before COUNT aggregates them.

| Start | Operation | Outcome |
| --- | --- | --- |
| Tickets table | COUNT open rows | 12 open |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#5) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/05-sql/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
2
```

</details>

## Experiment

Add a third open row. What changes in the aggregate?

Record your prediction, the observed change and one limitation of the example.
