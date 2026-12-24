# 108 · Context isolation

[Handoff token cost](../../../08-multi-agent/02-handoff-token-cost/docs/en.md) · [Phase index](../../) · [Orchestrator–worker](../../../08-multi-agent/04-orchestrator-worker/docs/en.md)

## The idea

Give each worker only the information needed for its assigned task.

| Start | Operation | Outcome |
| --- | --- | --- |
| Private record | Select fields | Worker sees ID |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#108) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/03-context-isolation/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{'id': 7}
```

</details>

## Experiment

Add a private field. Can the worker see it?

Record your prediction, the observed change and one limitation of the example.
