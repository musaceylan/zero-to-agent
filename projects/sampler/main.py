"""Temperature → top-k → nucleus sampling on a four-word vocabulary."""
import argparse
from collections import Counter
from math import exp, isfinite
from random import Random


def distribution(scores, temperature, k, p):
    if not scores or not all(map(isfinite, scores)) or not isfinite(temperature):
        raise ValueError("finite scores and temperature required")
    if temperature <= 0 or not 1 <= k <= len(scores) or not 0 < p <= 1:
        raise ValueError("require T > 0, 1 <= k <= vocabulary size, 0 < p <= 1")
    ranked = sorted(range(len(scores)), key=scores.__getitem__, reverse=True)[:k]
    peak = scores[ranked[0]]
    weights = {i: exp((scores[i] - peak) / temperature) for i in ranked}
    target = p * sum(weights.values())
    kept, mass = {}, 0.0
    for i, weight in weights.items():
        kept[i] = weight
        mass += weight
        if mass >= target:
            break
    return {i: weight / mass for i, weight in kept.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--temperature", type=float, default=1)
    parser.add_argument("-k", type=int, default=4)
    parser.add_argument("-p", type=float, default=.9)
    args = parser.parse_args()
    words = ["drops", "fails", "works", "restarts"]
    probs = distribution([3, 2, 1, 0], args.temperature, args.k, args.p)
    draws = Counter(Random(87).choices(list(probs), list(probs.values()), k=1000))
    for i, word in enumerate(words):
        print(f"{word:10s} target {probs.get(i, 0):6.2%}   observed {draws[i]/1000:6.2%}")
