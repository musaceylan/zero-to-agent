# 008 · FastAPI

[REST APIs & JSON](../../../01-python-backend/07-rest-apis-json/docs/en.md) · [Phase index](../../) · [SSE streaming](../../../01-python-backend/09-sse-streaming/docs/en.md)

## The idea

FastAPI matches the path and validates the parameter against its declared type.

| Start | Operation | Outcome |
| --- | --- | --- |
| GET /items/7 | Typed route | Handler gets 7 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#8) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/08-fastapi/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
7
```

</details>

## Experiment

Change the path to /items/abc. At which boundary would a typed route reject it?

Record your prediction, the observed change and one limitation of the example.
