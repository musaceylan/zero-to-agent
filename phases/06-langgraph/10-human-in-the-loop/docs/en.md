# 085 · Human in the loop

[Checkpoint & resume](../../../06-langgraph/09-checkpoint-resume/docs/en.md) · [Phase index](../../) · [Resume authorization](../../../06-langgraph/11-resume-authorization/docs/en.md)

## The idea

An interrupt pauses a persisted run until a person supplies a decision.

| Start | Operation | Outcome |
| --- | --- | --- |
| Proposed change | Interrupt for review | Apply decision |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#85) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/06-langgraph/10-human-in-the-loop/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
review
run
```

</details>

## Experiment

Send False to the paused generator. Which branch runs?

Record your prediction, the observed change and one limitation of the example.
