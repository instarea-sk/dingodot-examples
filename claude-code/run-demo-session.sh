#!/bin/sh
# A read-only session of Claude Code against the public DingoDot demo: list_companies -> company_overview ->
# trial_balance -> account_movements -> get_entry. No token: the demo is anonymous and read-only.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
url=${DINGODOT_DEMO_URL:-https://demo.dingodot.sk/mcp}

# Add the server once, for this project directory only (remove later with: claude mcp remove dingodot-demo).
claude mcp get dingodot-demo >/dev/null 2>&1 || claude mcp add --transport http dingodot-demo "$url"

# Run the prompt headless and allow only the five read tools it needs.
claude -p "$(cat "$here/drill-down-prompt.md")" \
  --allowedTools "mcp__dingodot-demo__list_companies,mcp__dingodot-demo__company_overview,mcp__dingodot-demo__trial_balance,mcp__dingodot-demo__account_movements,mcp__dingodot-demo__get_entry"
