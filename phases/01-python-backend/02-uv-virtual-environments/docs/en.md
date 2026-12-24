# 002 · uv & virtual environments

[Python](../../../01-python-backend/01-python/docs/en.md) · [Phase index](../../) · [async / await](../../../01-python-backend/03-async-await/docs/en.md)

## The idea

Each environment can install its own version of a library without changing the other project.

| Start | Operation | Outcome |
| --- | --- | --- |
| Two projects | uv venv in each | Separate packages |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#2) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/02-uv-virtual-environments/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
/usr isolated False
project/.venv isolated True
```

</details>

## Experiment

Compare these simulated prefixes with sys.prefix and sys.base_prefix inside a uv environment.

Record your prediction, the observed change and one limitation of the example.
