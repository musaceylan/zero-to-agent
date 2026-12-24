"""Offline exercise 145 — Lethal trifecta."""

risk = {"private", "untrusted", "outbound"}
for capabilities in [risk, risk - {"outbound"}]:
    print(risk <= capabilities)
