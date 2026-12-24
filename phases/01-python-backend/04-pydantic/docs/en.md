# 004 · Pydantic

[async / await](../../../01-python-backend/03-async-await/docs/en.md) · [Phase index](../../) · [SQL](../../../01-python-backend/05-sql/docs/en.md)

## The idea

A typed model can convert compatible strings to integers. Strict mode can reject that conversion.

| Start | Operation | Outcome |
| --- | --- | --- |
| id = "42" | Parse integer | id = 42 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#4) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/04-pydantic/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[42, None]
```

</details>

## Experiment

Replace 42 with a decimal string. How would strict validation differ from this simplified coercion?

Record your prediction, the observed change and one limitation of the example.
