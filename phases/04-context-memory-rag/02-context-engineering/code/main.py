"""Offline exercise 047 — Context engineering."""

docs = [("billing", "refund"), ("radio", "pairing")]
print(["answer with evidence"] + [text for tag, text in docs if tag == "radio"])
