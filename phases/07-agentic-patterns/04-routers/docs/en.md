# 094 · Routers

[Gates](../../../07-agentic-patterns/03-gates/docs/en.md) · [Phase index](../../) · [Voting](../../../07-agentic-patterns/05-voting/docs/en.md)

## The idea

Dispatch a task to a suitable handler and give uncertain cases a fallback.

| Start | Operation | Outcome |
| --- | --- | --- |
| “Invoice missing” | Classify intent | Billing path |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#94) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/04-routers/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
billing
```

</details>

## Experiment

Try an ambiguous request. When should routing defer to a human?

Record your prediction, the observed change and one limitation of the example.
