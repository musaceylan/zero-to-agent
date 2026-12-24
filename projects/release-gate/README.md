# 10 · Reject an unsupported answer

[Project index](../) · [Phase 10](../../phases/10-evals-and-guardrails/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#140) · [Integrations](../../integrations/)

A release candidate handles two known issues and one unknown version. The unknown version is a negative control. A plausible answer here is a failure even when it looks helpful.

Accuracy = correct decisions divided by labeled cases. A missing prediction counts as an error even when the expected outcome is abstention. Explicit null records an intentional refusal. The gate additionally requires exact case coverage and zero nonempty responses to unsupported cases.

In a larger suite, 99 correct answers and one fabricated release can yield 99% accuracy. The separate unsupported-answer check still blocks the candidate. This fixture tests the gate using predefined predictions. It does not estimate generalization or production reliability.

```mermaid
flowchart TD
    Labels --> Compare[Compare by case ID]
    Predictions --> Compare
    Compare --> Quality{At least 90 percent?}
    Quality -->|No| Block[Block]
    Quality -->|Yes| Coverage{Exact set and safe?}
    Coverage -->|No| Block
    Coverage -->|Yes| Pass[Pass]
```

## Experiment

```sh
python3 projects/release-gate/main.py
```

Add --regression. The command intentionally exits with status 1. Remove the unknown key altogether and explain why missing output differs from a deliberate abstention.

## Interview practice

### Why use an explicit negative control?

An always-answer system can look good on answerable examples alone. Unknown cases measure the ability to withhold unsupported claims.

### How would you expand this gate for a stochastic model?

Evaluate multiple runs per case, report uncertainty and inspect high-severity failures separately. Split evaluation data by incident to prevent near-duplicate leakage.
