# 095 · Voting

[Routers](../../../07-agentic-patterns/04-routers/docs/en.md) · [Phase index](../../) · [Plans as data](../../../07-agentic-patterns/06-plans-as-data/docs/en.md)

## The idea

Multiple attempts can outvote a single mistake, though shared biases can still dominate.

| Start | Operation | Outcome |
| --- | --- | --- |
| A · B · A | Count choices | A wins 2–1 |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#95) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/05-voting/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['A']
```

</details>

## Experiment

Add a B vote. How does the tie policy affect the result?

Record your prediction, the observed change and one limitation of the example.
