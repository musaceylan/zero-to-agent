"""Bound concurrency and preserve partial results when a worker times out."""
import argparse
import asyncio
import json


async def investigate(fail, slots=3):
    if slots < 1:
        raise ValueError("need at least one worker")
    permits = asyncio.Semaphore(slots)

    async def lookup(source):
        if source == "release" and fail:
            await asyncio.sleep(1)
        await asyncio.sleep(0.01)
        return {"ticket": "4.2", "release": {"affected": "4.2", "fix": "4.3"},
                "logs": "drop"}[source]

    async def worker(source):
        async with permits:
            try:
                return source, await asyncio.wait_for(lookup(source), timeout=.25)
            except asyncio.TimeoutError:
                return source, None

    facts = dict(await asyncio.gather(*(worker(s) for s in ("ticket", "release", "logs"))))
    note = facts["release"]
    supported = note and note["affected"] == facts["ticket"] and facts["logs"] == "drop"
    return {"sources": facts, "decision": note["fix"] if supported else "abstain"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", action="store_true")
    parser.add_argument("--slots", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(asyncio.run(investigate(args.timeout, args.slots)), indent=2))
