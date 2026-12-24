"""Tenant-scoped lookup and optional local MCP server over standard I/O."""
import argparse

RECORDS = {("A", 87): "open", ("B", 72): "closed"}


def status(tenant, ticket_id):
    return RECORDS.get((tenant, ticket_id), "missing")


def serve():
    from mcp.server.fastmcp import FastMCP

    server = FastMCP("Zero to Agent")

    @server.tool()
    def ticket_status(ticket_id: int) -> str:
        """Read a fictional ticket in this process's fixed training tenant."""
        return status("A", ticket_id)

    server.run(transport="stdio")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--ticket", type=int, default=87)
    args = parser.parse_args()
    if args.serve:
        serve()
    else:
        print(status("A", args.ticket))
