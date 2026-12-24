"""A bounded executor for a replayable sequence of proposed actions."""
import argparse
import json

TOOLS = {"ticket": (2, {"affected": "4.2"}), "release": (3, {"from": "4.2", "to": "4.3"})}


def run(proposals, budget, limit=5):
    trace, facts, seen = [], {}, set()
    result = {"status": "abstain", "trace": trace}
    for action in proposals:
        if len(trace) >= limit:
            result["status"] = "limit"
            break
        if action not in TOOLS or action in seen:
            result["status"] = "repeat" if action in seen else "invalid"
            break
        price, data = TOOLS[action]
        if price > budget:
            result["status"] = "budget"
            break
        budget -= price
        seen.add(action)
        facts.update(data)
        trace.append({"action": action, "remaining": budget})
        if "affected" in facts and facts["affected"] == facts.get("from"):
            result.update(status="verified", fix=facts["to"])
            break
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--budget", type=int, default=5)
    parser.add_argument("steps", nargs="*", default=["ticket", "release"])
    args = parser.parse_args()
    print(json.dumps(run(args.steps, args.budget), indent=2))
