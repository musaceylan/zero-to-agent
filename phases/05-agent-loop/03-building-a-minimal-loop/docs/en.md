# 063 · Building a minimal loop

[Agent loop](../../../05-agent-loop/02-agent-loop/docs/en.md) · [Phase index](../../) · [Tool design](../../../05-agent-loop/04-tool-design/docs/en.md)

## The idea

Keep a message list, stop on a final response and cap the number of iterations.

| Start | Operation | Outcome |
| --- | --- | --- |
| Call model | Run requested tool | Append result ↺ |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#63) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/03-building-a-minimal-loop/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['status?', 'lookup', 'open', 'finish']
```

</details>

## Experiment

Set the step limit to one. What is missing from the transcript?

Record your prediction, the observed change and one limitation of the example.
