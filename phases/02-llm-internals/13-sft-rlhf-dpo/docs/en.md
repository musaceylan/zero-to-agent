# 028 · SFT, RLHF & DPO

[Top-p & top-k](../../../02-llm-internals/12-top-p-top-k/docs/en.md) · [Phase index](../../) · [Hallucination](../../../02-llm-internals/14-hallucination/docs/en.md)

## The idea

SFT imitates demonstrations. RLHF can optimize a learned reward, while DPO learns directly from preferred pairs.

| Start | Operation | Outcome |
| --- | --- | --- |
| Example answers | Supervised tuning | Preference tuning |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#28) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/02-llm-internals/13-sft-rlhf-dpo/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
0.621
```

</details>

## Experiment

Swap chosen and rejected log probabilities. How does this single DPO loss change compared with the reference?

Record your prediction, the observed change and one limitation of the example.
