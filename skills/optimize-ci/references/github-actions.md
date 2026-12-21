# GitHub Actions measurements

Run from the requested checkout. Use the installed skill directory for the script and a private scratch directory for the report. The collector uses Python 3.9 or newer and an authenticated `gh`. It reads metadata only.

```bash
python3 -I "<this skill's directory>/scripts/analyze.py" --event pull_request --days 14 > "$scratch/before.json"
jq '{repo,since_utc,sampled_at,matching_runs,sampled_runs,sampled_attempts,errors,unlinked_pr_runs,rules}' "$scratch/before.json"
jq '.summary[] | del(.success_first_attempt.steps)' "$scratch/before.json"
jq '.heads[] | {pr,sha,last_observed,lead_over_next_s,unresolved}' "$scratch/before.json"
```

- Check the exit status before reading the report. A failed listing stops collection. Missing detail requests produce partial JSON and a failing exit. Treat gaps in individual protection sources separately. A 404 can mean absent protection or inadequate access.
- Start with the latest 50 runs across workflows. Set `--limit` from 1 to 100, `--workflow checks.yml` or a numeric workflow ID, `--event push` or `--event merge_group`, and `--since YYYY-MM-DD` (UTC) instead of `--days`. Compare sampled and matching counts before extrapolating. Use the same filters after a change. A creation window includes later attempts of those runs and excludes reruns of older runs.
- Budget for one listing, one jobs request per attempt, missing PR associations, branch rules and check runs per linked head, plus pagination. Four workers report remaining work every ten seconds. Each command times out after 40 seconds. The detail phase stops scheduling work after five minutes and lets bounded requests exit. Narrow the sample on timeout or throttling.
- Read `summary` by workflow and event. Distributions give count, median, nearest rank p90 and sum in seconds. Job and step cohorts use job name, runner group, sorted labels and release status. With a stable label present, a matching `run-ID-ATTEMPT`, semantic `version-...` and `packages-...` tuple marks a release cohort. Inspect original labels in `records`. Split by actual image, revision, architecture, package count and cache state when they change the workload. Keep ambiguous cohorts separate.
- Check `carried_jobs` when a retry lists earlier results under new job IDs. Count a completed execution with the same name, runner and timestamps only once across attempts of the same run. Treat missing attempts or runner identities as gaps.
- Count successful first attempts separately from failures, retries, cancellations and empty runs. Count assigned execution from every attempt, even a partial retry. Runner identity, a successful step or a positive step duration supports assignment. Empty runner fields without step evidence indicate no observed assignment. Missing allocation information stays unknown. Treat `observed_runner_s` as a partial sum when `untimed_jobs` is positive. Inspect `allocations` before interpreting a zero.
- Compare `pre_start_s` from job creation to assigned start with `unassigned_s` from creation to completion without assignment. Neither establishes the cause of a delay. Join scheduler timestamps for eligibility, next probe, dispatch, machine request, registration and assignment by repository, run, attempt and job ID. Split only observed intervals. Check approvals and prerequisites before calling a gap queue contention.
- Use `to_first_job_s` for workflow creation to first assigned start and `to_last_job_s` for the last active job finish including cancellations. Both omit reruns. The latter excludes trailing bookkeeping. `overlap_runner_s` is summed execution minus the union of assigned intervals. Overlap alone does not prove waste. Inspect logs for empty selections and first actionable failures.
- Join on PR number, base and the run's head SHA. Missing PR links use associated commits constrained by branch and PR lifetime. Count distinct observed heads separately from pushes. Check `unlinked_pr_runs` and verify unusual associations, including forks and reused branches.
- `heads` applies the **current** rulesets and classic required contexts to latest check runs on that SHA, including checks outside the sampled workflow. A tie has zero lead. A missing, ambiguous, pending or failed result withholds the last observed gate. Check legacy statuses, app identity, skipped checks, rule changes, merge commits, reviews, queue entries and external providers separately. A lead over the next check bounds the benefit only for independent finishes. Inspect `needs` before modeling a chain. Never report these timestamps as merge times.

For a selected outlier, inspect the workflow at the actual revision and use the exact attempt. Keep logs local and extract only relevant measurements.

```bash
gh run view "$run" --attempt "$attempt" --json event,headSha,jobs,url
gh run view "$run" --attempt "$attempt" --log > "$scratch/run.log"
gh api --paginate "repos/{owner}/{repo}/commits/$sha/statuses?per_page=100" --jq '.[] | [.context,.state,.created_at]'
gh pr view "$pr" --json baseRefName,headRefOid,mergedAt,reviewDecision,statusCheckRollup
gh pr checks "$pr" --required --json name,state,startedAt,completedAt,link
```

PR commands show the current head. Confirm its SHA before comparing with a historical attempt. For a nonzero checks exit distinguish pending and failing results from unavailable data.

## Shared setup and cost

Collect one complete report per requested repository in the same window. Use a fresh directory containing only these reports. Rank repeated successful first attempt steps before checking the underlying commands and pins.

```bash
jq -s '
  [ .[] | .repo as $repo | .summary[] | .success_first_attempt.steps[]
    | select(.n > 0) | {repo: $repo, step, labels, runner_group, n, sum} ]
  | group_by(.step, .labels, .runner_group)
  | map({step: .[0].step, labels: .[0].labels, pool: .[0].runner_group,
         repos: (map(.repo) | unique), calls: (map(.n) | add), seconds: (map(.sum) | add)})
  | map(select(.repos | length > 1)) | sort_by(-.seconds)
' "$scratch"/reports/*.json
```

- Compare common commands behind different step names too. Verify shared pool identity, permissions and tool versions. Subtract measured residual setup and shared overhead before ranking potential savings. Count cancelled and retried work from records separately.
- For hosted billing, apply the contract's minimum, rounding and rate to each billed unit. For self managed machines, deduplicate provider instance lifetimes across all jobs and repositories. Include startup, running, idle spares, cancelled reservations and teardown. Add storage, transfer and scheduler costs once. Reconcile unmatched machines separately. Missing machine records leave spend unknown.
- Apply included usage and eligible credits once per billing account and period, including other consumption. Recalculate the remaining charge after each proposal. For example, reducing eligible usage from $120 to $80 against a $100 expiring credit saves $40 gross and $20 cash when nothing else uses the credit.
