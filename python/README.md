# Python client

A minimal client built on the official MCP Python SDK (`mcp`, pinned in `pyproject.toml`). It connects to the demo
over streamable HTTP without authentication, lists the tools and calls `list_companies` and `company_overview`.

```sh
cd python
uv run demo_client.py                       # needs uv; or: pip install mcp==2.3.0 && python demo_client.py
```

An optional argument replaces the endpoint, for example a local DingoDot running in demo mode.

The client names itself `dingodot-examples-python` in the MCP handshake (`CLIENT_INFO`), so the operator can count
how often the example is used; change it freely.

The result keys are still Slovak (`firma`, `vysledok`, `naklady`, `vynosy`, ...). The server explains them in the
resource `dingodot://glossary/keys`; tool names, parameters and errors are English.
