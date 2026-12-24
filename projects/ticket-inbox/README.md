# 01 · One ticket despite retries

[Project index](../) · [Phase 01](../../phases/01-python-backend/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#15) · [Integrations](../../integrations/)

A support desk receives two copies of the same request after a timeout. The first handler may have committed its transaction before the reply disappeared. Repeating the write blindly produces two incidents for one fault.

Use a composite uniqueness constraint over the tenant and the request key. Insert first, read back the stored row and compare the original body inside the same transaction. Two independent clients can both observe a missing key before either inserts it. A database constraint resolves that race at the shared write boundary.

With n deliveries and u distinct valid tenant-key pairs, the expected number of rows is u. For n = 5 and u = 2, three deliveries are replays. A different body under the same key is a conflict. The demo compares raw strings, so even a whitespace change counts.

```mermaid
flowchart TD
    Request --> Insert{Unique pair?}
    Insert -->|New| Store[Store ticket]
    Insert -->|Replay| Compare{Same body?}
    Compare -->|Yes| Receipt[Existing ID]
    Compare -->|No| Reject[Conflict]
```

## Experiment

```sh
python3 projects/ticket-inbox/main.py --key r87
```

Run the command twice from the same directory, then add --body changed. Check that the third attempt raises a conflict. Change the key to accept a distinct incident. A local tickets.db file persists the receipts.

## Interview practice

### Why can't an in-memory dictionary protect two replicas?

Both replicas can accept the same key. Put the constraint in shared storage and verify concurrent retries still return a single ID.

### What if ticket creation also sends email?

A local commit cannot make an external send atomic. Store an outbox entry in the same transaction, use a stable delivery ID and check how the destination handles duplicate sends.
