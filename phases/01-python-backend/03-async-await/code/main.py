"""Offline exercise 003 — async / await."""

import asyncio

async def lookup():
    print("request")
    await asyncio.sleep(0)
    print("response")

async def main():
    job = asyncio.create_task(lookup())
    await asyncio.sleep(0)
    print("other work")
    await job

asyncio.run(main())
