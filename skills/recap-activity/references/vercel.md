# Vercel

Pass `--scope <team>` to every command (the `id` column of `vercel teams ls`), because inside a linked directory a command otherwise narrows itself to the linked project. The API takes epoch milliseconds, while `logs`, `activity`, and `alerts` take ISO 8601 with an offset.

Projects and the repos behind them; one repo can back several projects, and an unlinked project has none:

```
vercel api "/v9/projects?limit=100" -X GET --paginate --scope <team> --raw > projects.json
jq '.[] | {name, id, repo: (if .link.repo then "\(.link.org)/\(.link.repo)" else null end)}' projects.json
```

## Deployments

```
vercel api "/v6/deployments?since=<ms>&until=<ms>&limit=100&state=ERROR,CANCELED" -X GET --paginate --scope <team> --raw > deployments.json
```

Split the result by `state`, because the `state=ERROR` filter also returns BLOCKED deployments. Only ERROR is a failure; report the other two apart from it, grouped by `errorMessage`:

| `state` | Meaning |
|---|---|
| ERROR | The deployment failed. `errorCode` BLOCKED_PACKAGE belongs here: a vulnerable dependency stopped the build. |
| BLOCKED | The commit author has no access to the team. The deployment never built and has no log. |
| CANCELED | The build was skipped or superseded, most often with `the commit didn’t affect this project` or an ignored build step. |

- Narrow with `&app=<project>` and `&target=production` or `&target=preview`. Preview records carry `target: null`.
- Fields: `uid`, `name`, `url`, `created`, `state`, `target`, `errorCode`, `errorMessage`, `inspectorUrl`, `source`, `creator.username`, `meta.githubCommitSha`, `meta.githubCommitRef`, `meta.githubCommitMessage`, `meta.githubCommitAuthorLogin`, `meta.githubRepo`.
- Cluster by `name`, `errorCode`, and `errorMessage` with URLs, hashes, ids, and package versions normalized, keeping exit codes. Link the latest member's `inspectorUrl` as the sample.
- A message that only reports an exit code (`Command "..." exited with 1`) hides different causes unless its `errorCode` names one (`out_of_memory`, `BUILD_EXCEEDED_MAXIMUM_TIME`, `BLOCKED_PACKAGE`). Fetch the log of every such member and split the cluster by each log's first error line.
- The last good deployment before the first bad one, and whether the same project and target (and branch, for previews, through `meta.githubCommitRef`) still fails now:

```
vercel api "/v6/deployments?app=<project>&target=<target>&state=READY&until=<first-bad-created>&limit=1" -X GET --scope <team> --raw | jq '.deployments[0] | {uid, created, sha: .meta.githubCommitSha}'
vercel api "/v6/deployments?app=<project>&target=<target>&limit=1" -X GET --scope <team> --raw | jq '.deployments[0] | {uid, created, state}'
```

## Build log

```
vercel inspect <url-or-uid> --logs --scope <team> > build-<uid>.log 2>&1
grep -n -E 'Error|ERR!|error TS|Module not found|⨯|Failed' build-<uid>.log | head -20
```

The log arrives on stderr and the command exits 1 for a failed deployment; both are expected. The cause usually sits hundreds of lines above the final `Command "..." exited with 1`, so read around the earliest hit that names a cause, not the tail.

## Runtime

```
vercel logs requests --project <project> --scope <team> --since <iso> --until <iso> --query 'httpStatus >= 500 AND httpStatus < 600' --limit 10000 --json > http-5xx.jsonl
vercel logs --project <project> --scope <team> --since <iso> --until <iso> --query 'level:error OR level:fatal' --limit 10000 --json > errors.jsonl
```

- Each line is `{type, data}`, and the file ends with a summary line (`recordsReturned`, `pagination.hasMore`, `pagination.next`). While `next` is not null, continue with `vercel logs --next <cursor> --json`. Deduplicate the merged records by `requestId`, `timestamp`, and `message`, because records at a page boundary can repeat.
- `level:error` also holds whatever a function wrote to stderr, such as Node `(node:N) Warning:` lines. Cluster by message prefix and set warnings apart before calling anything an error.
- An empty file means a clean window only once an unfiltered `--limit 3` query shows logs exist in it; retention depends on the plan.

## Team activity and alerts

```
vercel activity --all --scope <team> --since <iso> --until <iso> --json --limit 100 > activity-1.json
vercel alerts --all --scope <team> --since <iso> --until <iso> --json --limit 100 > alerts.json
```

- Page with `--next <pagination.next>` until it is null. `--project <project>` replaces `--all` for one project.
- A person's events need the whole team paged, then filtered by `user.username`. A person digest leaves out `deployment` and `aliases-assigned` events, which mirror merged PRs.
