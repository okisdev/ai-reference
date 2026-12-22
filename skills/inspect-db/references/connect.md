# Database connections

| Route | When it applies | First command |
| --- | --- | --- |
| Neon MCP | The project uses Neon. | `list_projects`, then `list_branches` to pick the environment's branch, then `run_sql` with `project_id` and `branch_id`. Never call `get_connection_string`: it returns a password-bearing URL into the transcript. |
| wrangler d1 | A wrangler config declares `d1_databases`. | `npx wrangler d1 execute <db> --json --command "..."` with `--remote` for the deployed database or `--local` for the development one. Settle which one the ask means first. Local state lives at `.wrangler/state/v3/d1/miniflare-*/*.sqlite`. |
| Direct psql | A `DATABASE_URL` exists in `.env`. | `set -a; . ./.env; set +a`, then `psql "$DATABASE_URL" -c '...'`. Never echo the loaded values. |

## Drizzle

Push schema changes with:
```
set -a; . ./.env; set +a && pnpm exec drizzle-kit push
```
The hoisted workspace binary can resolve against the wrong package root. When it does, invoke the absolute one:
```
node node_modules/.pnpm/drizzle-kit@<ver>/node_modules/drizzle-kit/bin.cjs push
```
