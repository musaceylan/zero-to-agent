# 07 · Predict the critical path

[Project index](../) · [Phase 07](../../phases/07-agentic-patterns/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#98) · [Integrations](../../integrations/)

A planner can read tickets, release notes and logs independently. Review depends on all three. The order of a valid topological traversal does not tell you how long the job needs to run.

For each task v, earliest finish F(v) = duration(v) + max F(parent), with zero for an empty parent set. A topological traversal ensures all parent times are available. For independent reads lasting three, four and two seconds, a one-second review finishes at five seconds. Serial execution takes ten.

A faster two-second branch does not improve the five-second finish. Shortening the longest branch eventually makes another branch critical. The estimate assumes unrestricted worker capacity and ignores queueing, retries and network overhead.

```mermaid
flowchart TD
    Start --> T[Tickets 3 s]
    Start --> R[Release 4 s]
    Start --> L[Logs 2 s]
    T --> Review[Review 1 s]
    R --> Review
    L --> Review
    Review --> Done[Finish 5 s]
```

## Experiment

```sh
python3 projects/work-plan/main.py --release-time 4
```

Change --release-time from 4 to 1. Predict the new critical path before running it. Add a dependency from logs to tickets and recompute.

## Interview practice

### How do you detect a cycle before spending tokens?

Check every referenced task exists and run topological validation before dispatch. Reject unresolved cycles and return their task identifiers.

### Why might production exceed the estimate?

Limited worker slots, shared service quotas and retries can serialize branches. Compare planned and actual start times in traces.
