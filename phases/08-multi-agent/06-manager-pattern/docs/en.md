# 111 · Manager pattern

[Reviewer agents](../../../08-multi-agent/05-reviewer-agents/docs/en.md) · [Phase index](../../) · [Handoff pattern](../../../08-multi-agent/07-handoff-pattern/docs/en.md)

## The idea

The manager keeps control of the conversation while specialists return intermediate results.

| Start | Operation | Outcome |
| --- | --- | --- |
| Manager owns task | Consult specialist | Manager replies |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#111) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/08-multi-agent/06-manager-pattern/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
Manager reports ticket open
```

</details>

## Experiment

Add a second specialist. Who owns the final reply?

Record your prediction, the observed change and one limitation of the example.
