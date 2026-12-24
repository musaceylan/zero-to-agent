<div align="center">

# Zero to Agent

**Learn how AI agents work by tracing one support request from Python to production checks.**

[Interactive labs](https://musaceylan.github.io/zero-to-agent/) · [First lesson](phases/01-python-backend/01-python/docs/en.md) · [Incident review project](projects/incident-review/) · [Contribute](CONTRIBUTING.md)

**10 phases · 150 visual lessons · 150 runnable Python exercises · 10 projects**

[![Parallel agents investigating a fictional Bluetooth incident](preview.png)](https://musaceylan.github.io/zero-to-agent/)

</div>

## Start with a question

A Bluetooth connection drops after a software update. The best search result repeats the complaint. The second result explains the fix. What should the agent do if it sees only the first?

Try the **Retrieval** lab in the [browser](https://musaceylan.github.io/zero-to-agent/). Advance to scene four and move the passage limit from one to two. Then reproduce the change in Python.

```sh
git clone https://github.com/musaceylan/zero-to-agent.git
cd zero-to-agent
python3 projects/incident-review/review.py -k 1
python3 projects/incident-review/review.py -k 2
```

The first run gets one of three decisions right. The second gets all three. [Inspect the scoring rule and test cases](projects/incident-review/). These results describe a tiny fictional dataset.

## Learn by doing

[Explore all ten projects](projects/) · [Run real SDKs](integrations/) · [Study with an AI tutor](skills/)

Open [lesson 113](https://musaceylan.github.io/zero-to-agent/#113) to investigate a multi-agent system. Play the three steps, then try three different ways to study it.

| Mode | Try this |
| --- | --- |
| Experiment | Change worker slots from one to three. Explain why wall time falls while total worker time stays constant. |
| Python | Inspect the runnable program, predict its output and reveal the recorded result. |
| Interview | Answer a system design question, then compare your reasoning with the sample answer. |

Every lesson has a step animation and its own Python example. Each phase shares a parameter experiment, two interview questions and a technical guide with an architecture diagram. Three longer interactive labs cover sampling, retrieval and orchestration.

## Choose a path

| Goal | Start here | Finish by |
| --- | --- | --- |
| Learn Python for agents | [Phase 01](phases/01-python-backend/) | Making a repeated request safe |
| Understand language models | [Phase 02](phases/02-llm-internals/) | Changing a probability distribution |
| Build a retrieval workflow | [Phase 04](phases/04-context-memory-rag/) | [Testing missing evidence](projects/incident-review/) |
| Coordinate agents | [Phase 05](phases/05-agent-loop/) | [Comparing worker strategies](phases/08-multi-agent/) |
| Review an agent before release | [Phase 09](phases/09-mcp/) | [Checking failure cases](phases/10-evals-and-guardrails/) |

## Curriculum

Each phase links to 15 lessons. Pick a lesson, predict the result, run its example, then change one input. The visual guide includes search, practice mode and local progress tracking.

| Phase | Lessons | What you will practice | Project |
| --- | --- | --- | --- |
| 01 | [Python & backend](phases/01-python-backend/) | Validate a ticket and handle duplicate requests | [One ticket despite retries](projects/ticket-inbox/) |
| 02 | [How language models work](phases/02-llm-internals/) | Calculate how model scores become probabilities | [From logits to sampled words](projects/sampler/) |
| 03 | [LLM APIs & tool calling](phases/03-tool-calling/) | Handle tool requests and bound API costs | [A typed boundary for model proposals](projects/tool-router/) |
| 04 | [Context, memory & RAG](phases/04-context-memory-rag/) | Find the passage that supports an answer | [When the best match is the wrong evidence](projects/incident-review/) |
| 05 | [The agent loop](phases/05-agent-loop/) | Stop a loop when evidence runs out | [A loop with an explicit stopping rule](projects/investigator/) |
| 06 | [LangGraph](phases/06-langgraph/) | Model state changes and replay safely | [Recover a paused workflow](projects/checkpoint/) |
| 07 | [Agentic patterns](phases/07-agentic-patterns/) | Schedule tasks and enforce review gates | [Predict the critical path](projects/work-plan/) |
| 08 | [Multi-agent systems](phases/08-multi-agent/) | Delegate work and reconcile evidence | [Parallel work with incomplete evidence](projects/worker-pool/) |
| 09 | [Model Context Protocol](phases/09-mcp/) | Separate capabilities from permissions | [Expose a narrow lookup tool](projects/ticket-mcp/) |
| 10 | [Evals, tracing & guardrails](phases/10-evals-and-guardrails/) | Measure failures and enforce boundaries | [Reject an unsupported answer](projects/release-gate/) |

## Run and verify

Python 3.10+ is enough for the course examples and project. The short framework exercises use offline models. The [optional integration track](integrations/) uses LangGraph, MCP, OpenAI, Anthropic and Ollama SDKs. Provider requests require a separate explicit live command. The HTML guide also runs offline by opening index.html.

```sh
python3 phases/01-python-backend/01-python/code/main.py
python3 scripts/check.py
python3 -B scripts/test_projects.py
python3 -B projects/incident-review/test_review.py
```

Each lesson directory contains a guide in `docs/en.md` and a standalone program in `code/main.py`. See [the contributor guide](CONTRIBUTING.md) for browser checks and build instructions.

## Credits and further reading

[AI Engineering from Scratch](https://github.com/rohitg00/ai-engineering-from-scratch) inspired the phase layout and code-first learning paths. [AI Atlas](https://aiatlas.codefirsttech.ai/) inspired the interactive scenes.
The sequence follows [the Instagram roadmap by @datasciencebrain](https://www.instagram.com/reel/DhURBpsv2e-/). Titles are adapted and examples are original. Idempotency appears twice for HTTP retries and graph replay. Diagrams are conceptual examples. Numbers are illustrative.

- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [Model Context Protocol architecture](https://modelcontextprotocol.io/docs/learn/architecture)
- [Agent evaluation](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
