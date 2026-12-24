# 110 · Reviewer agents

[Orchestrator–worker](../../../08-multi-agent/04-orchestrator-worker/docs/en.md) · [Phase index](../../) · [Manager pattern](../../../08-multi-agent/06-manager-pattern/docs/en.md)

## The idea

Give a reviewer explicit criteria and access to the source material.

| Start | Operation | Outcome |
| --- | --- | --- |
| Draft + evidence | Independent review | Flag weak claim |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#110) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/05-reviewer-agents/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
revise
```

</details>

## Experiment

Change the draft to 4.3. Which finding disappears?

Record your prediction, the observed change and one limitation of the example.
