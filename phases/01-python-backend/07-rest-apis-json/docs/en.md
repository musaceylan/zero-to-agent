# 007 · REST APIs & JSON

[PostgreSQL](../../../01-python-backend/06-postgresql/docs/en.md) · [Phase index](../../) · [FastAPI](../../../01-python-backend/08-fastapi/docs/en.md)

## The idea

The URL identifies a ticket. JSON represents its fields in the response body.

| Start | Operation | Outcome |
| --- | --- | --- |
| GET /tickets/7 | Read resource | JSON object |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#7) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/07-rest-apis-json/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
200 {"state": "open"}
```

</details>

## Experiment

Request ticket 8. How should the status differ?

Record your prediction, the observed change and one limitation of the example.
