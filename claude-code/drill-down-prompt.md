Use only the `dingodot-demo` MCP server. It serves an invented demo company; every number is made up.

1. Call `list_companies` and take the `firma` slug of the company it returns.
2. Call `company_overview` for that company and the year 2026. Tell me the revenues, expenses and result, and how
   much cash and bank the company had at the end of the year.
3. Call `trial_balance` from 2026-01-01 to 2026-12-31. Pick the expense account (class 5) with the largest debit
   turnover that is not a payroll account (521, 524, 527 are payroll and are shown only as monthly totals).
4. Call `account_movements` for that account and the year. Show the three largest movements with their entry ids.
5. Call `get_entry` for the largest one. Show its lines (debit and credit), the source document and any matched bank
   transaction.

For every number, name the book it comes from and the entry id, so a person can check it. Do not try to change
anything: the server is read-only.
