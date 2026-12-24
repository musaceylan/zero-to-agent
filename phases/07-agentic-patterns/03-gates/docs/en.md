# 093 · Gates

[Per-action approval](../../../07-agentic-patterns/02-per-action-approval/docs/en.md) · [Phase index](../../) · [Routers](../../../07-agentic-patterns/04-routers/docs/en.md)

## The idea

A gate blocks progress until a required condition is satisfied.

| Start | Operation | Outcome |
| --- | --- | --- |
| Draft ready | Tests pass? | Release or hold |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#93) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/03-gates/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
hold
```

</details>

## Experiment

Fix the failing check. When does the release gate open?

Record your prediction, the observed change and one limitation of the example.
