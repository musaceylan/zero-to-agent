# 043 · Prompt caching

[Token cost math](../../../03-tool-calling/12-token-cost-math/docs/en.md) · [Phase index](../../) · [LiteLLM fallbacks](../../../03-tool-calling/14-litellm-fallbacks/docs/en.md)

## The idea

An eligible exact prefix can be reused while the new question still needs processing.

| Start | Operation | Outcome |
| --- | --- | --- |
| Repeated prefix | Reuse computation | Less prefix work |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#43) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/13-prompt-caching/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['rules', 'tools']
```

</details>

## Experiment

Move the variable text to the beginning. How much identical prefix remains?

Record your prediction, the observed change and one limitation of the example.
