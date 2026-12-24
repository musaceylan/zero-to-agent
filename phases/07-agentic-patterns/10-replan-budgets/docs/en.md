# 100 · Replan budgets

[Replanning](../../../07-agentic-patterns/09-replanning/docs/en.md) · [Phase index](../../) · [Reflection](../../../07-agentic-patterns/11-reflection/docs/en.md)

## The idea

Bound the planning process itself so rewriting a plan cannot consume the whole run.

| Start | Operation | Outcome |
| --- | --- | --- |
| Two revisions used | Third requested | Escalate |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#100) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/10-replan-budgets/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
revision 1
revision 2
escalate
```

</details>

## Experiment

Allow a third edit. How does the stopping point change?

Record your prediction, the observed change and one limitation of the example.
