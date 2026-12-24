# 029 · Hallucination

[SFT, RLHF & DPO](../../../02-llm-internals/13-sft-rlhf-dpo/docs/en.md) · [Phase index](../../) · [Precision & recall](../../../02-llm-internals/15-precision-recall/docs/en.md)

## The idea

A plausible detail may lack evidence. Check the original record before relying on a date.

| Start | Operation | Outcome |
| --- | --- | --- |
| No source date | Model guesses | “June 4” |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#29) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/14-hallucination/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
['date']
```

</details>

## Experiment

Add a source for the date. Does a matching field establish truth beyond this record?

Record your prediction, the observed change and one limitation of the example.
