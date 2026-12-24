# 05 · A loop with an explicit stopping rule

[Project index](../) · [Phase 05](../../phases/05-agent-loop/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#68) · [Integrations](../../integrations/)

An agent proposes looking up the ticket, then the release. Each accepted call changes a small fact table and consumes part of a budget. The executor can stop on evidence, a repeated action, a limit or exhaustion of proposals.

The invariant is remaining budget = initial budget − sum of executed prices. Check the next price before executing. Starting at five, a ticket costs two and a release costs three. At a budget of four the ticket still succeeds, but the release must never start. The trace records only calls that ran.

A decision needs both the affected version and a release whose source version matches it. A plan can finish all proposed work and still have insufficient evidence. This example models a fixed proposal stream so the stopping policy is reproducible.

```mermaid
flowchart TD
    Proposal --> Limits{Within limits?}
    Limits -->|No| Halt[Stop]
    Limits -->|Yes| Tool[Execute once]
    Tool --> Facts[Update evidence]
    Facts --> Verified{Supported?}
    Verified -->|Yes| End[Answer]
    Verified -->|No| Proposal
```

## Experiment

```sh
python3 projects/investigator/main.py --budget 5 ticket release
```

Compare ticket release with ticket ticket and release ticket. Lower the budget by one. Read the last trace event before each stop.

## Interview practice

### When might a repeated call be reasonable?

Polling an asynchronous job can be useful if its state changes. Use a bounded poll policy with elapsed time, job ID and progress rather than a blanket ban.

### How do you budget variable model costs?

Reserve an upper bound from input and maximum output tokens, reconcile actual usage and propagate remaining limits to child calls.
