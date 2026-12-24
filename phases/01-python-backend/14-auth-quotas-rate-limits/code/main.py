"""Offline exercise 014 — Auth, quotas & rate limits."""

def admit(known, used, burst):
    if not known:
        return "unknown"
    if used >= 10:
        return "quota"
    return "wait" if burst >= 3 else "ok"

print(admit(True, 9, 3))
