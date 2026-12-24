# 04 · When the best match is the wrong evidence

[Project index](../) · [Phase 04](../../phases/04-context-memory-rag/) · [Open visual](https://musaceylan.github.io/zero-to-agent/#60) · [Integrations](../../integrations/)

A driver reports Bluetooth drops after an update. The symptom ticket repeats the question verbatim. Only the release note identifies a fix. A better lexical match may still provide weaker evidence.

For term sets A and B, Jaccard similarity is the size of their intersection divided by the size of their union. The ticket scores 5 / 5. The release note shares three terms out of eight, so it scores 0.375. At k = 1 the answer is unavailable. At k = 2 the reviewer sees a matching component, affected version and release.

An answerable query can fail because retrieval missed the note or because the reviewer ignored it. Track both separately. This fixture uses a fixed phrase to isolate the affected version and abstains when supported releases disagree. Real release notes need a more robust parser.

```mermaid
flowchart TD
    Report --> Rank[Rank passages]
    Rank --> Select[Keep top k]
    Select --> Match{Unique supported release?}
    Match -->|Yes| Answer[Return version]
    Match -->|No| Stop[Abstain]
```

## Experiment

```sh
python3 projects/incident-review/review.py -k 2
```

Compare k = 1, k = 2 and k = 2 with --drop-release. Add a fourth case with the same version in another component. Check which results the reviewer should reject.

## Interview practice

### Can a reranker recover a missing document?

Only documents in the candidate pool can be reranked. Measure retrieval recall before changing the reranker, then inspect the order among retrieved passages.

### Should you always increase k?

More candidates can add coverage, latency, contradictions and prompt cost. Plot success and abstention rates against k on a labeled set.

## Compare the traces

| Experiment | Correct decisions | Explanation |
| --- | --- | --- |
| One hit | 1/3 | Only the deliberately unknown version gets the expected abstention. |
| Two hits | 3/3 | Both known incidents now have a release note. |
| Missing R43 | 2/3 | The Bluetooth fix loses its source. |

## Extend the evaluator

Add a fourth case for an unrelated component with the same version number. Run the tests and save two traces. Explain why increasing k cannot recover missing evidence. Then replace the text split with an explicit affected-version field and add a regression test for a release note phrased differently.

```sh
python3 -B projects/incident-review/test_review.py
```

This small deterministic fixture uses synthetic data and a rigid text convention. It demonstrates a review rule and does not establish production accuracy.
