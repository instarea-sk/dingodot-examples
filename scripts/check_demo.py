# /// script
# requires-python = ">=3.12"
# dependencies = ["mcp==2.3.0"]
# ///
"""Check that the examples still match the public DingoDot demo.

Reads only. It fails when a JSON snippet in a Markdown file does not parse, when the README misses a tool, resource
or prompt that the server offers, when the read-only allowlist of the starter differs from the server's read-only
tools, or when the demo stops answering as documented.

    uv run --script scripts/check_demo.py                    # https://demo.dingodot.sk/mcp
    DINGODOT_DEMO_URL=http://localhost:8000/mcp uv run --script scripts/check_demo.py
"""

from __future__ import annotations

import asyncio
import json
import os
import re
import sys
from pathlib import Path

from mcp import Client
from mcp.types import Implementation

ROOT = Path(__file__).resolve().parent.parent
DEMO_URL = os.environ.get("DINGODOT_DEMO_URL", "https://demo.dingodot.sk/mcp")
SERVER = "dingodot-demo"
PROPOSAL_TOOLS = {"propose_plan_row"}          # listed on the demo and refused there
JSON_BLOCK = re.compile(r"```json\n(.*?)```", re.DOTALL)


def check_json_snippets(errors: list[str]) -> None:
    for md in sorted(ROOT.rglob("*.md")):
        if ".venv" in md.parts:
            continue
        for number, block in enumerate(JSON_BLOCK.findall(md.read_text(encoding="utf-8")), start=1):
            try:
                json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"{md.relative_to(ROOT)}: JSON block {number} does not parse: {exc}")
    for path in (ROOT / "starter/.mcp.json", ROOT / "starter/.claude/settings.json"):
        json.loads(path.read_text(encoding="utf-8"))


async def check_server(errors: list[str]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    settings = json.loads((ROOT / "starter/.claude/settings.json").read_text(encoding="utf-8"))
    allowed = {rule.removeprefix(f"mcp__{SERVER}__") for rule in settings["permissions"]["allow"]}
    mcp_json = json.loads((ROOT / "starter/.mcp.json").read_text(encoding="utf-8"))
    if mcp_json["mcpServers"][SERVER]["url"] != "https://demo.dingodot.sk/mcp":
        errors.append("starter/.mcp.json does not point to the public demo")

    client_info = Implementation(name="dingodot-examples-check", version="0.1.1")
    async with Client(DEMO_URL, client_info=client_info) as client:
        if not (client.instructions or "").startswith("DEMO SERVER."):
            errors.append("the server instructions do not start with 'DEMO SERVER.'")

        tools = (await client.list_tools()).tools
        read_only = {t.name for t in tools if t.annotations and t.annotations.read_only_hint}
        other = {t.name for t in tools} - read_only
        print(f"{len(tools)} tools: {len(read_only)} read-only, other: {', '.join(sorted(other)) or 'none'}")
        if other != PROPOSAL_TOOLS:
            errors.append(f"tools that are not read-only: {sorted(other)}, expected {sorted(PROPOSAL_TOOLS)}")
        if allowed != read_only:
            errors.append(
                "starter/.claude/settings.json differs from the read-only tools: "
                f"missing {sorted(read_only - allowed)}, extra {sorted(allowed - read_only)}"
            )
        resources = [str(r.uri) for r in (await client.list_resources()).resources]
        prompts = [p.name for p in (await client.list_prompts()).prompts]
        print(f"{len(resources)} resources, {len(prompts)} prompts")
        for name in [t.name for t in tools] + resources + prompts:
            if f"`{name}`" not in readme:
                errors.append(f"README.md does not mention `{name}`")

        companies = await client.call_tool("list_companies", {})
        slugs = [row["firma"] for row in companies.structured_content["result"]]
        if slugs != ["demo"]:
            errors.append(f"list_companies returned {slugs}, expected ['demo']")


def main() -> int:
    errors: list[str] = []
    check_json_snippets(errors)
    asyncio.run(check_server(errors))
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    print("ok" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
