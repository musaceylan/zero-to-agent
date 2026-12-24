# 03 · A typed boundary for model proposals

[Project index](../) · [Phase 03](../../phases/03-tool-calling/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#36) · [Integrations](../../integrations/)

An assistant receives a ticket number from a model. Its output may be syntactically valid JSON yet contain an extra argument, a boolean ID or an operation the application never intended to offer.

Treat acceptance as the intersection of independent conditions. The value must be an object with exactly two expected keys, the operation must be lookup, and the identifier must be a positive integer. In Python, isinstance(True, int) is true, so the example checks the exact type. Passing these checks selects one fixed handler.

A missing record is a valid request with no match. An invalid request should never reach the handler. Keep those results distinct when measuring model errors. This fixture has one implicit user. In a deployed service, resolve identity from a trusted session and check record access before returning content.

```mermaid
flowchart TD
    JSON --> Shape{Valid shape?}
    Shape -->|No| Invalid[Invalid]
    Shape -->|Yes| Allow{Allowed tool and ID?}
    Allow -->|No| Invalid
    Allow -->|Yes| Query[Lookup]
    Query --> Result[Status or missing]
```

## Experiment

```sh
python3 projects/tool-router/main.py '{"tool":"lookup","id":87}'
```

Try an extra key, a boolean ID and an unknown positive ID. Compare the outcomes. For an actual SDK request, follow the integration guide.

## Interview practice

### Why validate locally if a model supports structured output?

A valid shape can still request a record outside the caller’s scope. Apply business rules and authorization in the handler.

### Which errors warrant a retry?

Transient service failures may justify a bounded retry. A malformed request needs correction. A denial should remain denied. Track those categories separately.
