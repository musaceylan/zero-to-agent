# 003 · async / await

[uv & virtual environments](../../../01-python-backend/02-uv-virtual-environments/docs/en.md) · [Phase index](../../) · [Pydantic](../../../01-python-backend/04-pydantic/docs/en.md)

## The idea

Awaiting network I/O lets the event loop run another ready task during the wait.

| Start | Operation | Outcome |
| --- | --- | --- |
| Slow lookup | await response | Other work runs |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#3) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/03-async-await/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
request
other work
response
```

</details>

## Experiment

Remove the first await. Which line moves?

Record your prediction, the observed change and one limitation of the example.
