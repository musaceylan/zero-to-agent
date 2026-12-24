"""Offline exercise 066 — Parallel tool calls."""

import asyncio

async def lookup(key):
    await asyncio.sleep(0)
    return key * 10

async def main():
    print(await asyncio.gather(lookup(7), lookup(8)))

asyncio.run(main())
