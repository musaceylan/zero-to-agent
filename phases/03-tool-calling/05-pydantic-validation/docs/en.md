# 035 · Pydantic validation

[Structured output](../../../03-tool-calling/04-structured-output/docs/en.md) · [Phase index](../../) · [Tool calling](../../../03-tool-calling/06-tool-calling/docs/en.md)

## The idea

Reject invalid model output before passing it to a downstream service.

| Start | Operation | Outcome |
| --- | --- | --- |
| priority = 9 | Require 1 to 5 | Validation error |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#35) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/05-pydantic-validation/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
[True, False, False]
```

</details>

## Experiment

Try True as a priority. Why check the exact type in a strict model?

Record your prediction, the observed change and one limitation of the example.
