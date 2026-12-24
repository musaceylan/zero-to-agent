---
name: agent-interview
description: Conduct a repository-grounded mock AI engineering interview, assess a concrete trade-off and ask one follow-up at a time.
---

Read projects/README.md. Resolve the chosen phase, then open its project README, Python program and associated cases in scripts/test_projects.py. If no phase is named, ask what role or system the learner wants to practice.

1. Give the fictional support scenario and one question from the Interview practice section. Withhold the model answer. Wait for a reply.
2. Evaluate the reply against the project mechanics. Score each dimension from zero to two. Zero means absent or incorrect, one means plausible but incomplete, two means correct and supported by a concrete example. The dimensions are mechanism, trade-off, failure handling and verification. Explain the score with a specific detail from the learner's answer.
3. Ask one follow-up that changes a single constraint, such as an unavailable worker, a strict cost limit or a replay. Wait for their revised answer. Acknowledge alternative designs when their assumptions are clear.
4. Show a concise improved answer based on the learner's response. Compare it with the relevant test or calculation. Label synthetic timings and avoid presenting them as measured production results.
5. End with the score out of eight, one strength, one gap and a targeted exercise. Do not access external services or modify the checkout.
