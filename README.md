[![Zero to Agent — AI engineering in 150 lessons and 10 Python projects](assets/zero-to-agent.svg)](https://musaceylan.github.io/zero-to-agent/)

<div align="center">

**Watch an AI agent work, change its inputs, then build it in Python.**

[**Open the course →**](https://musaceylan.github.io/zero-to-agent/) · [First lesson](https://musaceylan.github.io/zero-to-agent/#1) · [All projects](projects/)

Free in your browser. No setup or API key required.

</div>

## Can three workers make an agent three times faster?

A driver reports that Bluetooth keeps dropping after an update. Your agent needs to read a ticket, check the release notes, and inspect the logs. The three reads can overlap. The final review has to wait.

[![Simulated timeline. One worker takes 10 seconds. Three workers finish the reads in 4 seconds, then spend 1 second on review.](assets/worker-timeline.svg)](https://musaceylan.github.io/zero-to-agent/#113)

In this simulation, three workers cut the wait from **10 seconds to 5**. The longest read still takes four seconds, and review adds one more.

**What happens with two workers?** [Try lesson 113](https://musaceylan.github.io/zero-to-agent/#113) and move **Worker slots** to 2.

<details>
<summary>Check your prediction</summary>

**6 seconds.** The ticket and release notes start together. At second 3, the ticket worker picks up the logs. The release notes finish at second 4, the logs at second 5, and review at second 6.

Now try the [worker pool project](projects/worker-pool/) with `--timeout`. If the release notes never arrive, should the agent still recommend a fix?

</details>

## Pick your starting point

| If you want to… | Try this |
| --- | --- |
| Learn the basics | [Filter your first support tickets in Python](phases/01-python-backend/01-python/docs/en.md) |
| Understand how an LLM picks a word | [Change the temperature and watch the probabilities shift](https://musaceylan.github.io/zero-to-agent/#26) |
| Debug a retrieval system | [Discover why the best search result can miss the fix](https://musaceylan.github.io/zero-to-agent/#60) |
| Practice a system design interview | [Explain when to split one agent into several](https://musaceylan.github.io/zero-to-agent/#106) and open **Interview** |
| Connect a real SDK | [Run LangGraph, MCP, OpenAI, Anthropic, or Ollama](integrations/) |

<details>
<summary>Preview the interactive labs</summary>

[![Worker timelines, scene controls, and a simulated release timeout in the orchestration lab](preview.png)](https://musaceylan.github.io/zero-to-agent/)

The three guided labs cover **sampling**, **retrieval**, and **orchestration**. Step through a scene, change a parameter, or simulate a timeout. The examples use fictional data.

</details>

## Ten phases, ten projects

Each phase has **15 visual lessons**, a parameter experiment, and two interview questions. Every lesson includes a standalone Python example. Use **Practice mode** to predict the outcome of a diagram. Open **Python** to read the code and reveal its recorded output.

| Phase | Study | Build |
| :---: | --- | --- |
| 01 | [Python & backend](phases/01-python-backend/) | [A ticket inbox that handles retries](projects/ticket-inbox/) |
| 02 | [LLM internals](phases/02-llm-internals/) | [A token sampler with temperature, top-k, and top-p](projects/sampler/) |
| 03 | [APIs & tool calling](phases/03-tool-calling/) | [A router that validates model requests](projects/tool-router/) |
| 04 | [Context, memory & RAG](phases/04-context-memory-rag/) | [An incident reviewer that checks its sources](projects/incident-review/) |
| 05 | [The agent loop](phases/05-agent-loop/) | [An investigator with a spending limit](projects/investigator/) |
| 06 | [LangGraph & state](phases/06-langgraph/) | [A workflow that pauses for approval](projects/checkpoint/) |
| 07 | [Agentic patterns](phases/07-agentic-patterns/) | [A scheduler that finds the critical path](projects/work-plan/) |
| 08 | [Multi-agent systems](phases/08-multi-agent/) | [A worker pool that handles timeouts](projects/worker-pool/) |
| 09 | [Model Context Protocol](phases/09-mcp/) | [An MCP server for ticket lookup](projects/ticket-mcp/) |
| 10 | [Evals, tracing & guardrails](phases/10-evals-and-guardrails/) | [A release check that catches unsupported answers](projects/release-gate/) |

## Run the investigation locally

The core exercises and projects use **Python 3.10+** and the standard library. Run these commands to reproduce the timeline above.

```sh
git clone https://github.com/musaceylan/zero-to-agent.git
cd zero-to-agent
python3 projects/work-plan/main.py
```

Look for the review finishing at second **5** and a serial time of **10**. Then slow down the release lookup and simulate a missing source.

```sh
python3 projects/work-plan/main.py --release-time 8
python3 projects/worker-pool/main.py --timeout
```

The first command changes **when** the investigation finishes. The second changes **what the agent can responsibly say**. It keeps the other findings and returns `abstain`.

To study offline, open [index.html](index.html) from your local copy. The short exercises simulate external services. The [optional SDK examples](integrations/) include a local LangGraph workflow, an MCP client and server, and model calls that require an explicit `--live` flag.

## Study with an assistant

Give a coding assistant access to your checkout and try this prompt.

> Follow skills/agent-tutor/SKILL.md and teach me lesson 113. Let me predict the output before you explain it. Then ask what changes if a worker times out.

[Guided tutor](skills/agent-tutor/SKILL.md) · [Mock interviewer](skills/agent-interview/SKILL.md) · [How to use both](skills/)

## Contribute

Found a confusing example? [Open an issue](https://github.com/musaceylan/zero-to-agent/issues/new) with the lesson number, what you expected, and what happened. To improve a lesson, start with its `docs/en.md` and `code/main.py` files.

<details>
<summary>Run the course checks</summary>

```sh
python3 scripts/check.py
python3 -B scripts/test_projects.py
python3 -B projects/incident-review/test_review.py
```

See the [contributor guide](CONTRIBUTING.md) for browser tests and build instructions.

</details>

<details>
<summary>Credits and further reading</summary>

The course sequence follows [@datasciencebrain’s roadmap](https://www.instagram.com/reel/DhURBpsv2e-/). [AI Engineering from Scratch](https://github.com/rohitg00/ai-engineering-from-scratch) inspired the phase structure, and [AI Atlas](https://aiatlas.codefirsttech.ai/) inspired the interactive scenes. The exercises are original.

- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [Model Context Protocol architecture](https://modelcontextprotocol.io/docs/learn/architecture)
- [Evaluating AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)

</details>
