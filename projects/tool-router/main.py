"""Treat a model response as a proposal for one local, read-only operation."""
import argparse
import json


def route(raw):
    try:
        call = json.loads(raw)
    except json.JSONDecodeError:
        return "invalid"
    if not isinstance(call, dict) or call.keys() != {"tool", "id"}:
        return "invalid"
    if call["tool"] != "lookup" or type(call["id"]) is not int or call["id"] <= 0:
        return "invalid"
    return {87: "open", 72: "closed"}.get(call["id"], "missing")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("proposal", nargs="?", default='{"tool":"lookup","id":87}')
    print(route(parser.parse_args().proposal))
