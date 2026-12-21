# Changelog

Changes to these examples. Version numbers follow the entry `sk.dingodot/accounting` in the official MCP registry.
Changes to the DingoDot service itself (tools, demo, app) are in the
[service changelog](https://dingodot.eu/docs/changelog).

## Unreleased

- README: a 60-second start, configurations per client (claude.ai connector to be verified), five questions, a map
  of the 22 tools, 5 resources and 5 prompts, the e-invoice path in the demo, and the way from the demo to a real
  company.
- `starter/`: open it in Claude Code and the demo is the project server `dingodot-demo`; `CLAUDE.md` carries the
  rules for working with the ledger and is a template for your own project; the 21 read-only tools are allowed
  without asking.
- Issue forms: feedback from an AI builder, a demo problem, a client configuration report.
- CI: lint and a read-only check that the examples still match the demo (`scripts/check_demo.py`).
- `CONTRIBUTING.md`, `SECURITY.md`, a pull request template.
- The Python client names itself `dingodot-examples-python` in the MCP handshake.

## v0.1.1 – 19 December 2026

First public version, published together with version 0.1.1 of the registry entry `sk.dingodot/accounting`, which
points to this repository.

- Claude Code: a one-line setup, a drill-down prompt (`list_companies` → `company_overview` → `trial_balance` →
  `account_movements` → `get_entry`) and a headless script that allows only those five tools.
- Python: a minimal client on the official MCP SDK (`mcp==2.3.0`).
- Configurations for Claude Desktop (through `mcp-remote`), Cursor and VS Code, labelled "not yet verified by us".
- Claude artifacts: what works today and what does not.
- The demo endpoint, its limits, and what the demo is not.
