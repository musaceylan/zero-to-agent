# Incident review • When the best match is the wrong evidence

A driver reports Bluetooth drops after version 4.2. A ticket repeats the question almost word for word. A release note uses different wording but identifies the fix. Can a retrieval system tell the difference?

[Course](../../) · [Source](review.py) · [Tests](test_review.py)

## 1. Predict the failure

Run these commands from the repository root. Before each run, predict which of the three cases will receive an answer.

```sh
python3 projects/incident-review/review.py -k 1
python3 projects/incident-review/review.py -k 2
python3 projects/incident-review/review.py -k 2 --drop-release
```

## 2. Trace the decision

```mermaid
flowchart TD
    Q[Driver report] --> S[Rank passages by shared terms]
    S --> K[Keep top k]
    K --> V{One supported fix?}
    V -->|Yes| A[Report version]
    V -->|No| B[Abstain]
    A --> E[Check expected decision]
    B --> E
```

The ranker divides the number of distinct shared terms by the number of distinct terms in either text. For the first question the ticket scores 1.00 and the release note scores 0.38. The reviewer checks a component and an affected version before accepting a fix. It treats conflicting fixes as insufficient evidence.

| Experiment | Correct decisions | Explanation |
| --- | --- | --- |
| One hit | 1/3 | Only the deliberately unknown version gets the expected abstention. |
| Two hits | 3/3 | Both known incidents now have a release note. |
| Missing R43 | 2/3 | The Bluetooth fix loses its source. |

## 3. Extend the evaluator

Add a fourth case for an unrelated component with the same version number. Run the tests and save two traces. Explain why increasing k cannot recover missing evidence. Then replace the text split with an explicit affected-version field and add a regression test for a release note phrased differently.

```sh
python3 -B projects/incident-review/test_review.py
```

This small deterministic fixture uses synthetic data and a rigid text convention. It demonstrates a review rule and does not establish production accuracy.
