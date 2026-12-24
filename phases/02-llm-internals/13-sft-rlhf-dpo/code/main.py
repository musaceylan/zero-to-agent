"""Offline exercise 028 — SFT, RLHF & DPO."""

from math import exp, log1p

chosen, rejected = -1, -3
reference_gap = 0.5
margin = chosen - rejected - reference_gap
print(round(log1p(exp(-0.1 * margin)), 4))
