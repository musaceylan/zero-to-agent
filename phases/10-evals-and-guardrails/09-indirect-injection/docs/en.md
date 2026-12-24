# 144 · Indirect injection

[Prompt injection](../../../10-evals-and-guardrails/08-prompt-injection/docs/en.md) · [Phase index](../../) · [Lethal trifecta](../../../10-evals-and-guardrails/10-lethal-trifecta/docs/en.md)

## The idea

External documents may contain misleading instructions. Reading a page grants it no authority.

| Start | Operation | Outcome |
| --- | --- | --- |
| Retrieved page | Separate data from orders | Ignore embedded demand |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#144) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/10-evals-and-guardrails/09-indirect-injection/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['read']
```

</details>

## Experiment

Mark a retrieved instruction as document content. Can it grant permission?

Record your prediction, the observed change and one limitation of the example.
