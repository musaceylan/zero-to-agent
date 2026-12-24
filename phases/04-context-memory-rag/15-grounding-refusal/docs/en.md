# 060 · Grounding & refusal

[Reranking](../../../04-context-memory-rag/14-reranking/docs/en.md) · [Phase index](../../) · [Agent vs workflow](../../../05-agent-loop/01-agent-vs-workflow/docs/en.md)

## The idea

Retrieval-augmented generation uses retrieved evidence. Abstain when that evidence cannot support an answer.

| Start | Operation | Outcome |
| --- | --- | --- |
| Refund question | No policy found | Ask for policy |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#60) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/04-context-memory-rag/15-grounding-refusal/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
abstain
4.3
```

</details>

## Experiment

Increase k. When does the system have enough evidence?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[When the best match is the wrong evidence](../../../../projects/incident-review/) includes a diagram, a worked scenario and interview questions.
