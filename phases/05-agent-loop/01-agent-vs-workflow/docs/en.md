# 061 · Agent vs workflow

[Grounding & refusal](../../../04-context-memory-rag/15-grounding-refusal/docs/en.md) · [Phase index](../../) · [Agent loop](../../../05-agent-loop/02-agent-loop/docs/en.md)

## The idea

A workflow follows predefined transitions. An agent can choose its next action from the evidence.

| Start | Operation | Outcome |
| --- | --- | --- |
| New ticket | Fixed or chosen steps | Route to support |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#61) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/01-agent-vs-workflow/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
fixed ['search', 'answer']
adaptive ['search', 'answer']
```

</details>

## Experiment

Set evidence to true. Which path avoids another search?

Record your prediction, the observed change and one limitation of the example.
