"""Offline exercise 021 — Bi- vs cross-encoders."""

docs = ["reset password", "reset phone", "new password"]
query = "password reset"
ranked = sorted(docs, key=lambda d: len(set(query.split()) & set(d.split())), reverse=True)
for doc in ranked[:2]:
    print("pair to rerank", query, doc)
