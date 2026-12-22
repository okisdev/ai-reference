# GitHub Actions measurements

Run the collector from the requested checkout, with a private scratch directory for the report. It needs an authenticated `gh` and reads metadata only.

```bash
python3 -I "<this skill's directory>/scripts/analyze.py" --days 14 > "$scratch/before.json"
jq '{repo,since_utc,sampled_at,matching_runs,sampled_runs,sampled_attempts,errors,unlinked_pr_runs,rules}' "$scratch/before.json"
jq '.summary[] | del(.success_first_attempt.steps)' "$scratch/before.json"
jq '.heads[] | {pr,sha,last_observed,lead_over_next_s,unresolved}' "$scratch/before.json"
```

## Take the sample

- Without `--event` or `--workflow` it covers every workflow, which a cost question needs. Add `--event pull_request` for the wait on a pull request.
- It samples the latest 50 runs. Narrow with `--limit` from 1 to 100, `--workflow checks.yml` or a numeric workflow ID, `--event push` or `--event merge_group`, and `--since YYYY-MM-DD` (UTC) instead of `--days`. Use the same filters after a change.
- Compare the sampled and matching counts before extrapolating. The window selects runs by creation, so it includes later attempts of those runs and excludes reruns of older ones.
- Collection stops scheduling work after five minutes. On a timeout or throttling, narrow the sample.
- Check the exit status before reading the report: a failing exit with JSON means a partial sample. Gaps in protection sources appear under `rules` instead; a 404 there can mean absent protection or inadequate access.

## Read the report

- `summary` groups by workflow and event, and its job and step cohorts use job name, runner group, labels, and release status. Split a cohort by image, revision, architecture, package count, or cache state when they change the workload; the original labels stay in `records`.
- `carried_jobs` counts earlier results that a retry listed again under new job IDs. They are not new execution.
- An `unknown` allocation is not zero, so inspect `allocations` before interpreting one. `observed_runner_s` is a partial sum when `untimed_jobs` is positive.
- `overlap_runner_s` is summed execution minus the union of assigned intervals. Overlap alone does not prove waste, so inspect the logs for empty selections.
- `pre_start_s` runs from job creation to assigned start, and `unassigned_s` from creation to completion without an assignment. Neither establishes the cause of a delay. Join scheduler timestamps by repository, run, attempt, and job ID, and check approvals and prerequisites before calling a gap queue contention.
- `to_first_job_s` and `to_last_job_s` run from workflow creation to the first assigned start and the last active job finish, cancellations included. Both omit reruns.
- `heads` applies the **current** rulesets and classic required contexts to the latest check runs on that SHA. It does not see legacy statuses, past rule changes, reviews, queue entries, or external providers, so check those separately. Never report its timestamps as merge times.
- `lead_over_next_s` bounds the benefit only for independent finishes, so inspect `needs` before modeling a chain.
- `unlinked_pr_runs` counts runs that could not be joined to one PR, such as forks and reused branches.

## Inspect an outlier

Inspect the workflow at the revision that ran and use the exact attempt. Keep logs local and extract only the relevant measurements.

```bash
gh run view "$run" --attempt "$attempt" --json event,headSha,jobs,url
gh run view "$run" --attempt "$attempt" --log > "$scratch/run.log"
gh api --paginate "repos/{owner}/{repo}/commits/$sha/statuses?per_page=100" --jq '.[] | [.context,.state,.created_at]'
gh pr view "$pr" --json baseRefName,headRefOid,mergedAt,reviewDecision,statusCheckRollup
gh pr checks "$pr" --required --json name,state,startedAt,completedAt,link
```

The PR commands show the current head, so confirm its SHA before comparing with a historical attempt. `gh pr checks` exits nonzero for pending and failing results too, not only for unavailable data.

## Shared setup and cost

Collect one complete report per requested repository in the same window, in a fresh directory that contains only these reports. Rank the repeated steps of successful first attempts before checking the underlying commands and pins:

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

- Compare common commands behind different step names too, and verify that equal labels mean the same pool, permissions, and tool versions. Subtract the setup that would remain before ranking potential savings.
- For hosted billing, apply the contract's minimum, rounding, and rate to each billed unit.
- For self-managed machines, count each machine's lifetime once across all jobs and repositories, including startup, idle spares, cancelled reservations, and teardown. Add storage, transfer, and scheduler costs once. Missing machine records leave spend unknown.
- Apply included usage and eligible credits once per billing account and period, other consumption included, and recalculate the remaining charge after each proposal. For example, reducing eligible usage from $120 to $80 against a $100 expiring credit saves $40 gross and $20 cash when nothing else uses the credit.
