# 06 · Recover a paused workflow

[Project index](../) · [Phase 06](../../phases/06-langgraph/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#84) · [Integrations](../../integrations/)

A draft needs review. A process restart between request and approval must preserve the pause. The first invocation creates a review row, the second may consume approval, and further runs must find the completed state.

The durable invariant is at most one draft per thread. In this example the draft insert and state update share a SQLite transaction. A crash before commit rolls both changes back. A crash after commit leaves the completed state visible to a repeated request. Sending an external message would require an additional delivery protocol.

Compare the local database with the optional LangGraph example. LangGraph interrupts a node and resumes it with a command. The example uses an in-memory saver, so it demonstrates resumption within one process only. Keep work before an interrupt safe to repeat.

```mermaid
flowchart TD
    Start --> Saved{Run exists?}
    Saved -->|No| Pause[Persist review]
    Saved -->|Yes| Check{Approved and pending?}
    Check -->|Yes| Commit[Insert draft and mark done]
    Check -->|No| Return[Return current state]
```

## Experiment

```sh
python3 projects/checkpoint/main.py --thread ticket87
```

Run once, repeat with --approve twice, then try a fresh thread. Inspect the durable checkpoints.db file. Approval is simulated by the CLI.

## Interview practice

### What belongs in a checkpoint?

Persist the thread, pending operation, relevant state and stable references to durable outputs. Avoid retaining unnecessary sensitive content.

### What if the draft changes after approval?

Bind approval to an immutable revision, invalidate it on edits and check the approver’s authority before consuming it.
