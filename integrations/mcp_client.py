"""Spawn the course server and make two requests over real MCP stdio."""
import asyncio
from pathlib import Path
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def query():
    script = Path(__file__).resolve().parents[1] / "projects/ticket-mcp/main.py"
    params = StdioServerParameters(command=sys.executable, args=[str(script), "--serve"])
    async with stdio_client(params) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = [tool.name for tool in tools.tools]
            if names != ["ticket_status"]:
                raise RuntimeError("unexpected tool inventory")
            answers = {}
            for key in [87, 72]:
                result = await session.call_tool("ticket_status", {"ticket_id": key})
                if result.isError:
                    raise RuntimeError(f"lookup failed for {key}")
                answers[key] = result.content[0].text
            return answers


if __name__ == "__main__":
    print(asyncio.run(query()))
