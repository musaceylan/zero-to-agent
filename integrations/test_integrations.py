"""Exercise SDK serialization and response parsing without provider traffic."""
import asyncio
import json
import unittest
import anthropic
import httpx
import ollama
import openai
from providers import propose, route
from graph import run
from mcp_client import query

ANSWER = '{"tool":"lookup","id":87}'


def reply(request):
    data = json.loads(request.content)
    assert data["model"] == "fixture"
    if request.url.path == "/v1/responses":
        assert "87" in data["input"]
        return httpx.Response(200, json={
            "id": "resp_demo", "object": "response", "created_at": 1, "model": "fixture",
            "status": "completed", "output": [{"type": "message", "role": "assistant",
            "id": "msg_demo", "status": "completed",
            "content": [{"type": "output_text", "text": ANSWER, "annotations": []}]}]})
    if request.url.path == "/v1/messages":
        assert "87" in data["messages"][0]["content"]
        return httpx.Response(200, json={"id": "msg_demo", "type": "message",
            "role": "assistant", "model": "fixture", "stop_reason": "end_turn",
            "usage": {"input_tokens": 10, "output_tokens": 10},
            "content": [{"type": "text", "text": ANSWER}]})
    if request.url.path == "/api/generate":
        assert "87" in data["prompt"]
        return httpx.Response(200, json={"model": "fixture", "response": ANSWER, "done": True})
    raise AssertionError(request.url.path)


class Integrations(unittest.TestCase):
    def test_clients(self):
        transport = httpx.MockTransport(reply)
        for name, client in [
            ("openai", openai.OpenAI(api_key="fixture", base_url="https://example.org/v1",
                                     http_client=httpx.Client(transport=transport))),
            ("anthropic", anthropic.Anthropic(api_key="fixture", base_url="https://example.org",
                                             http_client=httpx.Client(transport=transport))),
            ("ollama", ollama.Client(host="http://localhost:11434", transport=transport)),
        ]:
            with self.subTest(provider=name):
                self.assertEqual(route(propose(name, "fixture", client)), "open")

    def test_graph(self):
        self.assertEqual(run(True), "approved")
        self.assertEqual(run(False), "cancelled")

    def test_protocol(self):
        self.assertEqual(asyncio.run(asyncio.wait_for(query(), 20)), {87: "open", 72: "missing"})


if __name__ == "__main__":
    unittest.main()
