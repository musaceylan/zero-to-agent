# 099 · Replanning

[DAG execution](../../../07-agentic-patterns/08-dag-execution/docs/en.md) · [Phase index](../../) · [Replan budgets](../../../07-agentic-patterns/10-replan-budgets/docs/en.md)

## The idea

Change the route when new evidence breaks an assumption and preserve verified work.

| Start | Operation | Outcome |
| --- | --- | --- |
| Source missing | Revise remaining steps | Use archive |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#99) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/07-agentic-patterns/09-replanning/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['read archive', 'verify', 'reply']
```

</details>

## Experiment

Mark the source available. Which part of the plan stays fixed?

Record your prediction, the observed change and one limitation of the example.
