# 009 · SSE streaming

[FastAPI](../../../01-python-backend/08-fastapi/docs/en.md) · [Phase index](../../) · [Git & GitHub](../../../01-python-backend/10-git-github/docs/en.md)

## The idea

Server-sent events let a browser receive successive updates over one HTTP response.

| Start | Operation | Outcome |
| --- | --- | --- |
| Open connection | Server sends events | Live status |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#9) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/09-sse-streaming/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
queued
done
```

</details>

## Experiment

Add a second data line to one event. Which delimiter separates events?

Record your prediction, the observed change and one limitation of the example.
