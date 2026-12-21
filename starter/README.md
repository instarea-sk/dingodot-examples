# Starter for Claude Code

Open this folder in Claude Code and ask about the demo company. Nothing to configure:

```sh
cd starter
claude
```

| File | What it does |
| --- | --- |
| [`.mcp.json`](.mcp.json) | Adds the public demo `https://demo.dingodot.sk/mcp` as the project server `dingodot-demo`. Claude Code asks once whether to use it. |
| [`CLAUDE.md`](CLAUDE.md) | The rules for working with the ledger: where numbers come from, books, account numbers, citations, what the agent may change. |
| [`.claude/settings.json`](.claude/settings.json) | Allows the 21 read-only tools of `dingodot-demo` without asking each time. The proposal tool `propose_plan_row` is not on the list, so Claude Code still asks before calling it (the demo refuses it anyway). |

Then ask, for example: "What profit did Ukážková s.r.o. make in 2026, and which costs were the highest?"

To use the rules in your own project, copy `CLAUDE.md` there. To undo your approval of the server, run
`claude mcp reset-project-choices` in this folder.
