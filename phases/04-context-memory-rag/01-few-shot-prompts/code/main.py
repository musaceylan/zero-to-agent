"""Offline exercise 046 — Few-shot prompts."""

examples = [("card declined", "billing"), ("cannot sign in", "access")]
print("\n".join(f"{x} -> {y}" for x, y in examples))
print("password reset -> ?")
