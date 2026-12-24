# 08 · Parallel work with incomplete evidence

[Project index](../) · [Phase 08](../../phases/08-multi-agent/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#113) · [Integrations](../../integrations/)

A ticket worker finds version 4.2, a release worker reports a fix and a log worker confirms the symptom. Their tasks can overlap. A reviewer waits for all results and declines to name a fix if a required source times out.

A semaphore limits active work. Three ten-millisecond waits take roughly one wave with three slots or three waves with one. The timeout begins after acquiring a slot, so it bounds service time only. An end-to-end deadline must also cover waiting for a slot and the final review.

For a fixed set of calls, the total tokens are the sum across all calls whether sequential or parallel. Context duplication, coordination and retries may change that set. Compare total input and output tokens separately from wall-clock latency.

```mermaid
flowchart TD
    Coordinator --> A[Ticket]
    Coordinator --> B[Release]
    Coordinator --> C[Logs]
    A --> Merge{All required facts?}
    B --> Merge
    C --> Merge
    Merge -->|Yes| Answer[Answer]
    Merge -->|No| Hold[Abstain]
```

## Experiment

```sh
python3 projects/worker-pool/main.py --slots 3
```

Repeat with --slots 1 and --timeout. Observe the two useful results that survive the timeout. Add a global timeout and compare its scope with the existing local timeout.

## Interview practice

### When would you keep one agent?

Start with a shared workflow when tools and permissions overlap. Split only for measurable quality, isolation or latency gains, and compare task success at equal budgets.

### Does parallelism always improve tail latency?

The slowest required branch sets the join time. Extra branches add opportunities for slow responses, and shared capacity can introduce queueing. Measure p95 for complete requests.
