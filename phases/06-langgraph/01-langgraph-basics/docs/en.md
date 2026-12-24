# 076 · LangGraph basics

[Step logging](../../../05-agent-loop/15-step-logging/docs/en.md) · [Phase index](../../) · [Graph state](../../../06-langgraph/02-graph-state/docs/en.md)

## The idea

A compiled graph runs functions connected by transitions over shared state.

| Start | Operation | Outcome |
| --- | --- | --- |
| START | Triage → respond | END |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#76) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/01-langgraph-basics/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
triage
reply
END
```

</details>

## Experiment

Insert a review node before END. What state reaches it?

Record your prediction, the observed change and one limitation of the example.
