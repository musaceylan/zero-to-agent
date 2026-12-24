# 084 · Checkpoint & resume

[Postgres checkpointer](../../../06-langgraph/08-postgres-checkpointer/docs/en.md) · [Phase index](../../) · [Human in the loop](../../../06-langgraph/10-human-in-the-loop/docs/en.md)

## The idea

Resume from a saved point. Some code can execute again, so protect external writes.

| Start | Operation | Outcome |
| --- | --- | --- |
| Run interrupted | Load thread | Continue work |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#84) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/09-checkpoint-resume/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['verify', 'reply']
```

</details>

## Experiment

Set next_step to zero. Which operations repeat?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[Recover a paused workflow](../../../../projects/checkpoint/) includes a diagram, a worked scenario and interview questions.
