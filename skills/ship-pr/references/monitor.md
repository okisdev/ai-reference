# Monitor cycle

The mechanics behind ship-pr steps 3 and 4. The heartbeat, the budget, the drop rule, and the merge gate are in `SKILL.md`.

- [Waiting](#waiting): the bounded watch, the poll that replaces it, and deferred jobs
- [Each pass](#each-pass): required set, check state, stale green, reviewers, threads, merge state, merge body, drafts

Put OWNER and REPO from the Repository probe into every query. Fetch fresh state on each pass, including the head SHA (`gh pr view <n> --json headRefOid`), because after a push the head moves, review bots run again, and checks and threads change.

## Waiting

- **Bound every wait** below the shell tool's time limit with this wrapper, which sends SIGTERM and exits 124 when the seconds after `alarm` run out. A bare `alarm 540; exec` does not stop gh, whose Go runtime catches SIGALRM and keeps running.

  ```bash
  perl -e '$p=fork or exec @ARGV; $SIG{ALRM}=sub{$t=1; kill TERM=>$p}; alarm 270; waitpid $p,0; exit($t ? 124 : $? & 127 ? 128+($? & 127) : $? >> 8)' <command>
  ```

  A wait that hits the bound with items still pending is a heartbeat tick, not a failure. Show the status line and wait again.
- **Watch.** The usual command under the wrapper is `gh pr checks <n> --watch --interval 30`, or `gh run watch <run-id> --exit-status` for a single run. The wait set is every rollup check and every review in flight, review bots included. `--watch` returns when the items registered so far settle, so read the rollup again afterwards and keep watching if anything new is pending.
- **Background.** Start each wait as a background command when the harness offers one, and use the time for work that does not depend on it: `verify-pr` on the current head, the next batch of fixes, another PR. Block in the foreground only when nothing else can move, because a foreground watch holds the session for the whole CI run.
- **After a push**, wait until the rollup lists a run for the new head. Otherwise `--watch` returns at once on the previous head's settled checks. Under the wrapper with `alarm 120`:

  ```bash
  sh -c 'until [ "$(gh pr view <n> --json headRefOid,statusCheckRollup --jq "if .headRefOid == \"<sha>\" then (.statusCheckRollup | length) else 0 end")" -gt 0 ]; do sleep 5; done'
  ```

  An approval or a move out of draft can queue new runs too, so read the rollup again after either.
- **Bounded poll.** Use it when the rollup does not cover the wait, or when the watch command itself has failed three times in a row (EOF, 5xx). A single such failure ends the command, not the wait, so start the watch again. Under the wrapper with `alarm 270`:

  ```bash
  sh -c 'until gh pr view <n> --json statusCheckRollup --jq "[.statusCheckRollup[] | select((.status // \"COMPLETED\") != \"COMPLETED\" or .state == \"PENDING\" or .state == \"EXPECTED\")] | length == 0" | grep -qx true; do sleep 30; done'
  ```

  Each time it returns, show the status line and read `gh pr view <n> --json statusCheckRollup,headRefOid,reviews`. Stop when the awaited items settle or the step 3 budget runs out.
- **Deferred jobs.** Before calling an item quiet, find out whether a scheduler is holding it. Read the current run and attempt on the reviewed head:

  ```bash
  gh api --paginate "repos/$OWNER/$REPO/actions/runs/$run/attempts/$attempt/jobs?per_page=100" --jq '.jobs[] | [.id,.name,.status,.conclusion,.created_at,.started_at,.runner_id,.labels]'
  ```

  Match the job ID and attempt to the authorized scheduler's records, and check the last probe, the outstanding artifact, the next dispatch, and the deadline. Ignore callbacks for older attempts.
  - A scheduled probe that shows current progress stays pending.
  - A queued job or a blank runner alone proves nothing. Tell approval, budget, capacity, a missing route, and a registration failure apart, and report the evidence that is missing and the next check.
  - Do not dispatch a second time, rerun publishing, or bypass a hold.
  - On an expired deadline, a confirmed dispatch failure, or an exhausted budget, report the blocker and stop the actions that depend on it.
- **Quiet items.** An item is quiet when its timestamps are unchanged across two consecutive ticks and a fresh lookup of the run agrees. Required checks, unresolved scheduler holds, and active external probes are never quiet, and a stale heartbeat alone never authorizes a merge.

## Each pass

### Required set

Discover the required checks once, from the first source that yields data:

1. `gh pr checks <n> --required` (exit 0 all passed, 8 some pending, 1 some failed)
2. the ruleset's `required_status_checks[].context`, from `gh api repos/$OWNER/$REPO/rules/branches/$BASE`
3. the legacy branch protection contexts

A 404 means the branch is not protected, and a 403 means the token lacks scope. Both fall through to the next source; neither means there are no required checks. When discovery fails, keep pending CI in the wait set. Always read `required_approving_review_count` from the ruleset or the protection payload, because `gh pr checks` does not report it. Required checks are exempt from the quiet rule and from red overrides.

### Check state

Wait with `gh pr checks <n> --watch --fail-fast --interval <seconds>`, which returns on the first red so that the fix can start. Then classify from `gh pr view <n> --json statusCheckRollup`:

- Count only the most recently started run of each check name on the head. An older run of the same name is history.
- Read both node shapes: CheckRun `.name` plus `.conclusion`, and StatusContext `.context` plus `.state`.
- pass is SUCCESS, NEUTRAL, or SKIPPED. fail is FAILURE, ERROR, CANCELLED, TIMED_OUT, or ACTION_REQUIRED. Anything else is pending.
- Ignore the rollup's `isRequired` field, which is unreliable on ruleset repositories.

A red check that is not simply a defect in the PR:

| Situation | How to recognize it | What to do |
|---|---|---|
| Inherited failure | Unrelated to the PR's diff, and the same check is green on the current base | Update the branch from the base and watch again; do not patch it in this PR. |
| Flake | A known flaky suite, or an infrastructure error unrelated to the diff | Rerun once and report both outcomes. A second red is a real failure, unless it matches an open issue that tracks the flake and touches none of the PR's files: then rerun, add the hit to that issue, and leave the fix to its own PR. |
| Review bot infrastructure | The bot's check is TIMED_OUT or CANCELLED with no review on this head, or is FAILURE within seconds with a log naming its own quota, billing, or subscription | Rerun once. If the rerun is refused or ends the same way, drop it like a quiet item and name it in the report. |
| CI refused for billing | The job fails within seconds, runs no step, and has an annotation about the account's payments or spending limit | On that first tick, confirm that the base's latest run fails the same way, run the workflow's commands locally, and ask the user once to skip it, with the results. Do not wait out the window, and do not skip it on a project memory. |
| Stale deployment status | A preview deploy's commit status is still pending after the deployment finished | Read the deployment itself (`gh api repos/$OWNER/$REPO/deployments --jq '.[] | select(.sha == "<head>")'`, then its `statuses_url`, or the platform's CLI). When it reports success, count the check as pass and say so in the status line. |

### Stale green

A green is evidence about the base it ran against.

1. Take the newest completion time across the rollup (CheckRun `completedAt`, StatusContext `createdAt`).
2. Find the base tip at that time: `gh api -X GET "repos/$OWNER/$REPO/commits" -f sha=$BASE -f until=<timestamp> -f per_page=1 --jq '.[0].sha'`.
3. List what the base changed since: `gh api "repos/$OWNER/$REPO/compare/<base tip then>...$BASE" --jq '[.files[].filename]'`.
4. Compare with the PR's files: `gh pr view <n> --json files --jq '[.files[].path]'`.

When the lists share a file, the green is stale: refresh the head and let its checks settle before reading the gate again. When they do not, the green stands, whatever its age. To refresh, run `gh pr update-branch <n>`, or merge the fetched base and push; on the GitButler path, `but pull` and restack.

### Reviewer states

Reduce `gh pr view <n> --json reviews` to each author's latest state-changing review (APPROVED, CHANGES_REQUESTED, DISMISSED; COMMENTED never changes approval). List every gating reviewer, meaning a human or a ruleset-required reviewer, still in CHANGES_REQUESTED, and count the distinct current APPROVED reviewers against `required_approving_review_count`. Identify bots by `user.type == "Bot"` from `gh api --paginate repos/$OWNER/$REPO/pulls/<n>/reviews`, never by login. Paginate, because a bot that reviews every push fills the first page.

### Review threads

Run ship-pr's own reviewThreads query, with the number passed by `-F` as a JSON Int. Select each thread's `id`, `isResolved`, `isOutdated`, and `comments(first: 1){nodes{databaseId}}`, and page past `first: 100` with `pageInfo.hasNextPage` and `endCursor`. The `id` resolves a thread, the `databaseId` takes the reply, and `isResolved` answers gate condition (2). Only the question of whether a comment is valid, noise, or stale goes to `verify-pr-comments`. Resolve each thread before the next tick, because GitHub's state is the only record that keeps a later tick from replying twice.

### Merge state

Read `gh pr view <n> --json state,mergedAt,mergeable,mergeStateStatus,isDraft`.

| State | Action |
|---|---|
| MERGED | The PR merged outside the loop: stop polling and go to cleanup. |
| CLOSED | End the loop with a report. |
| UNKNOWN | Wait; GitHub is still computing. |
| BLOCKED | A required approval or check is outstanding: keep polling. |
| BEHIND, head branch owned | Refresh the head as under Stale green, then poll again. |
| BEHIND, head on a fork ship-pr cannot push to | Stop watching and report the blocker. |
| DIRTY, CONFLICTING, DRAFT | Never merge. |

**Conflicts during a refresh.** Resolve only the mechanical part. Regenerate a conflicted lockfile or other generated file (size budgets, snapshots, codegen output) with the command that writes it, scan for leftover conflict markers, and run the covering checks before pushing. A semantic conflict in source is a blocker to report.

**Merge queue.** On a base with a merge queue, the merge command enqueues the PR and says that the queue sets the merge strategy. `gh pr view` has no queue field, so read:

```bash
gh api graphql -f query='query($o:String!,$r:String!,$n:Int!){repository(owner:$o,name:$r){pullRequest(number:$n){isInMergeQueue mergeQueueEntry{state position}}}}' -f o=$OWNER -f r=$REPO -F n=<n>
```

Keep the queued PR as a pending item, with its queue state and position on each tick, until it is MERGED. Report its removal from the queue as the blocker. A queued PR must leave the queue (`dequeuePullRequest`) before a user-passed `--admin` can merge it.

### Merge body

When a squash merge's commits carry `Assisted-by: <host>/t/<owner>/<repo>/<trace id>` trace links, pass one line for the whole PR, `--body "Assisted-by: <host>/pr/<owner>/<repo>/<n>"`, with the owner and repository in lowercase. That page resolves every trace of the PR's commits, so do not list them one by one.

### Draft state

- A PR ship-pr opened with `--draft` is a hold. Keep watching, and neither run `gh pr ready` nor merge until the user marks it ready.
- A draft the user asked to ship that ship-pr did not open (a bot's or a contributor's) is marked ready with `gh pr ready <n>` when the loop starts. The checks and review bots the draft had skipped then join the wait set.
