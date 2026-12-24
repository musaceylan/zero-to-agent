"""Offline exercise 060 — Grounding & refusal."""

docs = [{"symptom": "drops"}, {"fix": "4.3"}]
for k in (1, 2):
    print(next((d["fix"] for d in docs[:k] if "fix" in d), "abstain"))
