# Connect real SDKs

The course and all ten project entry points work without these packages. This optional track uses the Python SDKs directly. Run commands from the repository root. Tested with Python 3.12 on Linux.

## Set up an isolated environment

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r integrations/requirements.txt
python -B integrations/test_integrations.py
```

The tests use in-process HTTP fixtures for OpenAI, Anthropic and Ollama. They run a real LangGraph interrupt and a real MCP subprocess locally. No model endpoint is required. Exact direct dependency versions are in [requirements.txt](requirements.txt).

## Resume a graph

```sh
python integrations/graph.py
python integrations/graph.py --approve
```

Compare cancelled with approved. Each invocation creates an independent run. The [graph](graph.py) pauses at a review node and resumes on the same thread in memory. Compare durability with the [SQLite workflow](../projects/checkpoint/).

## Inspect a tool boundary

```sh
python integrations/mcp_client.py
```

The [client](mcp_client.py) starts the [server](../projects/ticket-mcp/main.py) over stdio, checks its advertised tool name and looks up 87 and 72. Expect open and missing, respectively. Tenant A can see only 87. Standard error may also show SDK logs.

## Ask a model to propose a lookup

Read the [fixed prompt](providers.py) before sending it. Choose one provider. Set MODEL to a model available to you. The OpenAI and Anthropic examples use OPENAI_API_KEY and ANTHROPIC_API_KEY respectively through their SDKs. Use your own secret manager or environment. Never commit credentials. Remote calls can incur charges. For Ollama, start your local service and select an installed local model.

```sh
python integrations/providers.py ollama --model "$MODEL" --live
python integrations/providers.py openai --model "$MODEL" --live
python integrations/providers.py anthropic --model "$MODEL" --live
```

The CLI sends one fixed fictional request to the selected provider. The model proposes JSON and the [router](../projects/tool-router/main.py) validates it before looking up a synthetic ticket. This demonstrates a portable JSON contract. Provider-native function calling is a separate interface. A reply containing Markdown fences or extra fields will produce invalid. A well-formed lookup for ticket 87 produces open.

## References

[OpenAI Python](https://github.com/openai/openai-python) · [Anthropic Python](https://github.com/anthropics/anthropic-sdk-python) · [Ollama Python](https://github.com/ollama/ollama-python) · [LangGraph](https://docs.langchain.com/oss/python/langgraph/quickstart) · [MCP Python](https://github.com/modelcontextprotocol/python-sdk)
