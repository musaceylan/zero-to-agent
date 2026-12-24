"""Ask a selected provider for one JSON proposal. No credentials in browser code."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "projects/tool-router"))
from main import route

PROMPT = ('Return only a JSON object with keys "tool" and "id". '
          'The available tool is "lookup". Look up ticket 87 using an integer id.')


def propose(provider, model, client=None):
    if provider == "openai":
        from openai import OpenAI

        api = client or OpenAI(timeout=30, max_retries=0)
        response = api.responses.create(model=model, input=PROMPT, max_output_tokens=256)
        return response.output_text
    if provider == "anthropic":
        from anthropic import Anthropic

        api = client or Anthropic(timeout=30, max_retries=0)
        message = api.messages.create(model=model, max_tokens=256,
                                      messages=[{"role": "user", "content": PROMPT}])
        return "".join(part.text for part in message.content if part.type == "text")
    if provider == "ollama":
        from ollama import Client

        api = client or Client(host="http://127.0.0.1:11434", timeout=60, trust_env=False)
        return api.generate(model=model, prompt=PROMPT, format="json").response
    raise ValueError("unknown provider")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("provider", choices=["openai", "anthropic", "ollama"])
    parser.add_argument("--model", required=True)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if not args.live:
        parser.error("Review the fixed prompt and supply --live to send it.")
    print("Local tool result:", route(propose(args.provider, args.model)))
