# 064 · Tool design

[Building a minimal loop](../../../05-agent-loop/03-building-a-minimal-loop/docs/en.md) · [Phase index](../../) · [Dynamic tool loading](../../../05-agent-loop/05-dynamic-tool-loading/docs/en.md)

## The idea

A narrow function with explicit inputs and predictable results reduces ambiguity.

| Start | Operation | Outcome |
| --- | --- | --- |
| Need status | read_status(7) | Open |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#64) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/05-agent-loop/04-tool-design/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
open
```

</details>

## Experiment

Add an internal note. Does it leak through the status tool?

Record your prediction, the observed change and one limitation of the example.
