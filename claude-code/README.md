# Claude Code

Connect once:

```sh
claude mcp add --transport http dingodot-demo https://demo.dingodot.sk/mcp
```

Then start `claude` and ask, for example, "List the companies I can read in DingoDot", or paste the prompt from
[`drill-down-prompt.md`](drill-down-prompt.md). It walks the usual drill-down of an agent:

`list_companies` → `company_overview` → `trial_balance` → `account_movements` → `get_entry`

[`run-demo-session.sh`](run-demo-session.sh) does the same headless (`claude -p`), with only those five tools
allowed. Set `DINGODOT_DEMO_URL` to use another endpoint.

Without any setup: open [`../starter/`](../starter/) in Claude Code. Its `.mcp.json` adds the demo as a project
server and its `CLAUDE.md` holds the rules for working with the ledger.
