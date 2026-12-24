# 036 · Tool calling

[Pydantic validation](../../../03-tool-calling/05-pydantic-validation/docs/en.md) · [Phase index](../../) · [Tool schemas](../../../03-tool-calling/07-tool-schemas/docs/en.md)

## The idea

The model proposes arguments. The application decides whether to authorize and run the function.

| Start | Operation | Outcome |
| --- | --- | --- |
| “Find ticket 7” | Propose lookup(7) | App executes |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#36) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/03-tool-calling/06-tool-calling/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
open
```

</details>

## Experiment

Replace lookup with delete. Where should authorization happen?

Record your prediction, the observed change and one limitation of the example.

## Technical guide

[A typed boundary for model proposals](../../../../projects/tool-router/) includes a diagram, a worked scenario and interview questions.
