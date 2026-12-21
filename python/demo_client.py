"""Minimal MCP client for the public read-only DingoDot demo.

Connects over streamable HTTP without authentication, lists the tools and calls two read tools: list_companies and
company_overview for the invented demo company. Nothing is written; the demo refuses every change.

    uv run demo_client.py                                   # https://demo.dingodot.sk/mcp
    uv run demo_client.py https://demo.dingodot.sk/mcp      # or another endpoint
"""

from __future__ import annotations

import asyncio
import json
import sys

from mcp import Client
from mcp.types import Implementation

DEMO_URL = "https://demo.dingodot.sk/mcp"
YEAR = 2026                        # the demo company holds the year 2026
# Names this example in the MCP handshake, so the operator can count how often it is used. Change it freely.
CLIENT_INFO = Implementation(name="dingodot-examples-python", version="0.1.1")


async def main(url: str) -> int:
    async with Client(url, client_info=CLIENT_INFO) as client:
        listed = await client.list_tools()
        print(f"{len(listed.tools)} tools:")
        for tool in listed.tools:
            print(f"  {tool.name}: {tool.title or ''}")

        companies = await client.call_tool("list_companies", {})
        rows = companies.structured_content["result"]
        print("\ncompanies:", json.dumps(rows, ensure_ascii=False))
        if not rows:
            print("no company is served here", file=sys.stderr)
            return 1
        slug = rows[0]["firma"]          # result keys are still Slovak: firma = company slug

        overview = await client.call_tool("company_overview", {"company": slug, "year": YEAR})
        if overview.is_error:
            print("error:", json.dumps(overview.structured_content, ensure_ascii=False), file=sys.stderr)
            return 1
        data = overview.structured_content
        result = data["vysledok"]["vsetko_zauctovane"]       # vysledok = result, naklady/vynosy = expenses/revenues
        print(f"\n{data['nazov']} ({YEAR}, book {data['book']}):")
        print(f"  revenues {result['vynosy']} EUR, expenses {result['naklady']} EUR, result {result['vysledok']} EUR")
        print(f"  cash and bank {data['peniaze']['spolu']} EUR, receivables {data['saldo']['pohladavky']} EUR")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else DEMO_URL)))
