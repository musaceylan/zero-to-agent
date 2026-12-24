# 02 · From logits to sampled words

[Project index](../) · [Phase 02](../../phases/02-llm-internals/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#26) · [Integrations](../../integrations/)

A model produces four scores. You want to change the variety of completions without retraining the model. Temperature rescales differences between scores, while filtering decides which candidates may survive.

For score zᵢ, compute wᵢ = exp((zᵢ − max(z)) / T). Translate every score by the same constant and its probability stays unchanged because the common factor cancels. Subtracting the maximum also keeps exponentials bounded by one. With scores 3 and 2, the odds of the first word are exp(1/T) to one. At T = 0.5 the odds rise to about 7.39 to one.

The program ranks by score, keeps k, then takes the smallest prefix reaching p of the retained mass. Finally it normalizes that prefix. With probabilities 0.6, 0.3 and 0.1, k = 2 and p = 0.65, the first word alone passes because 0.6 / 0.9 exceeds 0.65. Reversing the filter order would retain two.

```mermaid
flowchart TD
    Scores --> TopK[Keep k largest]
    TopK --> Weights[Temperature weights]
    Weights --> Prefix[Accumulate mass]
    Prefix --> Normalize[Normalize and draw]
```

## Experiment

```sh
python3 projects/sampler/main.py --temperature 1 -k 4 -p 0.9
```

Compare --temperature 0.3 against --temperature 2. Keep k and p fixed. Explain the difference between the target distribution and the frequencies from 1,000 seeded draws.

## Interview practice

### Why can an increase in temperature have no effect?

If k equals one, only a single candidate is available. Inspect the retained vocabulary before blaming the random generator.

### How would you test a stochastic decoder?

Verify normalization and support exactly. For sampling, repeat with independent seeds and compare frequencies with sampling uncertainty. A single generated sentence tells little about the distribution.
