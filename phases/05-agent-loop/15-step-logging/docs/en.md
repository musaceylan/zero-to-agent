# 075 · Step logging

[Completion checks](../../../05-agent-loop/14-completion-checks/docs/en.md) · [Phase index](../../) · [LangGraph basics](../../../06-langgraph/01-langgraph-basics/docs/en.md)

## The idea

A redacted event per action helps locate the first failure without retaining private payloads.

| Start | Operation | Outcome |
| --- | --- | --- |
| Tool invoked | Record time and status | Run timeline |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#75) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/15-step-logging/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
{"tool": "lookup", "status": "ok"}
```

</details>

## Experiment

Add a sensitive argument. Which fields are retained?

Record your prediction, the observed change and one limitation of the example.
