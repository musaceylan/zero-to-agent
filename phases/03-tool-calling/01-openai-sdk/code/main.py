"""Offline exercise 031 — OpenAI SDK."""

response = {"output": [{"content": [{"type": "output_text", "text": "Open"}]}]}
print("".join(part["text"] for item in response["output"]
              for part in item.get("content", []) if part["type"] == "output_text"))
