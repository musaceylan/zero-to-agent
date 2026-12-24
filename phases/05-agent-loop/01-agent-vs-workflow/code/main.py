"""Offline exercise 061 — Agent vs workflow."""

evidence = False
print("fixed", ["search", "answer"])
print("adaptive", ["answer"] if evidence else ["search", "answer"])
