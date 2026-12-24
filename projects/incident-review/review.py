"""Evaluate evidence coverage on fictional release notes, without an API key."""
import argparse
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    source: str
    text: str
    fix: str | None = None


CORPUS = (
    Passage("T87", "Bluetooth drops after update 4.2"),
    Passage("R43", "Bluetooth 4.2 drops fixed in 4.3", "4.3"),
    Passage("T72", "Screen freezes after update 2.0"),
    Passage("R21", "Screen 2.0 freezes fixed in 2.1", "2.1"),
    Passage("FAQ", "Bluetooth pairing guide"),
)
CASES = (
    ("Bluetooth drops after update 4.2", "4.3"),
    ("Screen freezes after update 2.0", "2.1"),
    ("Bluetooth drops after update 9.1", None),
)


def terms(text):
    return set(re.findall(r"\d+\.\d+|[a-z]+", text.lower()))


def retrieve(query, k, corpus=CORPUS):
    """Rank passages by Jaccard similarity, preserving source order on ties."""
    if k < 1:
        raise ValueError("k must be positive")
    words = terms(query)
    hits = []
    for doc in corpus:
        other = terms(doc.text)
        overlap = words & other
        if overlap:
            hits.append((len(overlap) / len(words | other), doc))
    return sorted(hits, key=lambda pair: pair[0], reverse=True)[:k]


def review(query, hits):
    """Require a matching component and affected version in a release record."""
    versions = re.findall(r"\d+\.\d+", query)
    components = terms(query) & {"bluetooth", "screen"}
    if len(versions) != 1 or len(components) != 1:
        return None
    matches = set()
    for _, doc in hits:
        affected = doc.text.partition(" fixed in ")[0]
        if doc.fix and components | {versions[0]} <= terms(affected):
            matches.add(doc.fix)
    return matches.pop() if len(matches) == 1 else None


def evaluate(k, corpus=CORPUS):
    correct = 0
    for query, expected in CASES:
        hits = retrieve(query, k, corpus)
        answer = review(query, hits)
        correct += answer == expected
        trace = " ".join(f"{doc.source}={score:.2f}" for score, doc in hits)
        print(f"{query} | {trace} | {answer or 'abstain'}")
    print(f"Correct decisions {correct}/{len(CASES)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-k", type=int, default=2, choices=range(1, len(CORPUS) + 1))
    parser.add_argument("--drop-release", action="store_true")
    args = parser.parse_args()
    docs = [doc for doc in CORPUS if not args.drop_release or doc.source != "R43"]
    evaluate(args.k, docs)
