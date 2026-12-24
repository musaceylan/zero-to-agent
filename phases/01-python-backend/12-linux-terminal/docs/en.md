# 012 · Linux & terminal

[Docker](../../../01-python-backend/11-docker/docs/en.md) · [Phase index](../../) · [Row-level security](../../../01-python-backend/13-row-level-security/docs/en.md)

## The idea

A shell lets you combine small programs to inspect a running service.

| Start | Operation | Outcome |
| --- | --- | --- |
| service.log | grep ERROR | Matching lines |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#12) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/12-linux-terminal/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
ERROR timeout
```

</details>

## Experiment

Try matching WARN instead. What would grep print?

Record your prediction, the observed change and one limitation of the example.
