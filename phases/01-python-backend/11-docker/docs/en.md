# 011 · Docker

[Git & GitHub](../../../01-python-backend/10-git-github/docs/en.md) · [Phase index](../../) · [Linux & terminal](../../../01-python-backend/12-linux-terminal/docs/en.md)

## The idea

An image packages dependencies. Each container runs an instance of that image.

| Start | Operation | Outcome |
| --- | --- | --- |
| Code + runtime | Build image | Run container |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#11) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/11-docker/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'port': 9000} {'port': 8000}
```

</details>

## Experiment

Change one container's settings. Does the other inherit the change in this simplified layer model?

Record your prediction, the observed change and one limitation of the example.
