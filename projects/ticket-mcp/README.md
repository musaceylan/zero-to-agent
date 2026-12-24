# 09 · Expose a narrow lookup tool

[Project index](../) · [Phase 09](../../phases/09-mcp/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#131) · [Integrations](../../integrations/)

A ticket server has records for two tenants. The tool schema accepts only the numeric ID. The server selects a fixed training tenant, so a caller cannot choose the tenant through model arguments.

The lookup key is the pair (tenant, ticket ID). Searching for tenant B’s ticket in A’s namespace yields the same missing response as an unknown ID. The response exposes only status. In production the authenticated session must supply the tenant and permissions. This local demonstration has no remote authentication.

The optional client starts a real MCP process, initializes a session, discovers tools and makes two calls. With one session and n lookups, setup work can be amortized across n operations. A long session still needs authorization checks as permissions change.

```mermaid
flowchart TD
    Client --> Init[Initialize]
    Init --> List[Discover tool]
    List --> Call[Submit ticket ID]
    Call --> Scope[Apply local scope]
    Scope --> Read[Lookup status]
    Read --> Reply[Return status or missing]
```

## Experiment

```sh
python3 projects/ticket-mcp/main.py --ticket 87
```

Try --ticket 72 and --ticket 999. Then run the MCP client in the integration guide. Inspect the difference between business logic and the transport.

## Interview practice

### Why omit tenant from the model arguments?

The server must determine the caller’s authorized scope independently. A client-supplied tenant name cannot establish access.

### What changes when moving to remote HTTP?

Introduce authenticated sessions, per-request authorization, scoped logs and connection limits. Test data separation across clients before enabling shared access.
