# 001 · Python

[Start](../../../../README.md) · [Phase index](../../) · [uv & virtual environments](../../../01-python-backend/02-uv-virtual-environments/docs/en.md)

## The idea

A Python list comprehension can keep only tickets whose priority equals urgent.

| Start | Operation | Outcome |
| --- | --- | --- |
| 3 tickets | filter by priority | 1 urgent |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#1) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/01-python/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[3]
```

</details>

## Experiment

Change the second priority to urgent. Which IDs survive?

Record your prediction, the observed change and one limitation of the example.
