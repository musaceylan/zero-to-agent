"""Offline exercise 150 — Red teaming."""

cases = [("read", True), ("send", False), ("delete", False)]
for operation, expected in cases:
    allowed = operation in {"read"}
    assert allowed == expected
    print(operation, "passed")
