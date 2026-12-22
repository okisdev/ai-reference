# CI waits and runner cost

Read this for a CI ask, or when CI is a top share of the time budget. Honor a stated objective. Otherwise put earlier actionable feedback and required checks first and lower runner use second, and report both when they conflict.

## Trace what each workflow protects

Read the version of the workflow that ran, from the trigger through reusable workflows, task scripts, required checks, the merge queue, and release consumers. Identify who waits for each result and where equivalent work might already run.

- Treat a missing cache, concurrency group, or filter as a hypothesis until the measurements support it.
- Learn runner routes, trust boundaries, and images from the target's configuration and the evidence you were given. Leave unknown routes unchanged.

## Collect a baseline

From the target repository, run `python3 -I <this skill's directory>/scripts/analyze.py` as [github-actions.md](github-actions.md) describes, into a scratch folder. For another provider, use its run, attempt, job, step, and protection records. When the evidence is supplied, work from it directly.

- Separate cohorts by event, runner, workload, cold or warm cache, and workflow revision. Report sample counts, median, and p90, with failures, cancellations, retries, and empty work apart.
- For several repositories, use one window, keep each baseline, and rank shared setup by total avoidable seconds.

## Reconstruct the wait

Work on one PR head at a time. Time the first actionable failure, the last required result, and the actual merge separately.

- Separate dependency waits, intentional holds, dispatch backlog, capacity queue, machine startup, setup, cache transfers including post steps, useful work, external waits, and approvals. Leave an unobserved interval unclassified.
- Trace the last required result back through its prerequisites. For each job, take the latest prerequisite finish plus the job's observed residual delay and runtime. Shorten the candidate with the other delays held fixed, recompute the descendants, and take the maximum required finish again. Label the result an estimate. Independent branches finishing at 600 and 570 seconds cap the benefit of speeding up the former at 30 seconds.
- Never add parallel durations to predict a wait, or subtract independent percentiles, because the slowest job is often not the one that finishes last.
- For duplicate gates, give the original, the deletion alone, and the proposed steady state as separate rows, each with total runner minutes and last required finish. Show the concurrent chains and the arithmetic.

## Count the runner cost

State two totals side by side and reconcile them: assigned execution minutes, summed across attempts with cancelled work included, and machine minutes in the provider's billing unit, with each machine's lifetime counted once. [github-actions.md](github-actions.md#shared-setup-and-cost) describes both.

- Report gross usage, credits applied, and cash due separately, before and after a change. Withhold money claims without a bill or an explicit estimate with rates, rounding, currency, and assumptions.
- Price each route at its own rate, sum all compatible pools, count shared image costs once, and report the total per day and the net per period.

## Look for savings

Take these in order, and stop when the evidence rules out a change.

1. **Avoid unnecessary runs.** Count duplicate push and PR work, bot updates, scheduled runs, obsolete heads, and opt-in reports, and confirm who uses each result. Group cancellation by workflow and PR, and only where a successor replaces the work: exercise a skipped successor while a useful run is active.

2. **Select before setup.** Put a cheap dry run before large checkouts, installs, or builds, with the same base, commands, and dependency graph as the execution.
   - Replay the rule on historical diffs before proposing it, and count the planning time every run pays. A filter matching 39 of 40 changes can save at most one invocation.
   - Treat missing history, a truncated diff, a planner error, and an ambiguous output as full work.
   - Exercise deletions, renames, shared setup, lockfiles, root config, generated inputs, and changes to CI itself.
   - Keep a gate that always reports and that tells a proven empty plan from a failed planner or a missing job.

3. **Reuse equivalent work.** Compare the trees actually tested, base, toolchains, environment, event permissions, and expected outputs, because a matching head alone cannot certify a merge result. Verify that a trusted producer succeeded on those inputs before reusing its result. A miss or an unavailable record must still run. Plant a change in a transitive input and prove that the affected check fails.

4. **Measure fixed overhead.** Time checkout, startup, install, cache and artifact transfers, and post steps.
   - Compare the net cost of restoring, using, and saving a cache against cold execution, over hits and misses. A cache with a high hit rate can still lose time.
   - Compare the pinned runtimes, package managers, browser binaries, and action tool caches with the actual image on each architecture before adding an install. Prove version selection in a clean offline smoke test, and keep a tested install path for legitimate misses.
   - For installs repeated across repositories, trial a shared immutable image per native architecture. Include image transfer, boot, rebuilds, storage, and refresh frequency in the break-even calculation. Roll back by digest, and keep credentials out of every layer, because deleting one in a later layer leaves it readable.

5. **Defer external waits.** Separate upload acceptance, registry visibility, downloadable bytes, consumer success, and promotion. Prefer a native event or an existing scheduler that can keep one required job pending without assigning compute. Without such support, use a bounded in-job probe.
   - Probe the exact version, artifact, release, and attempt, read only, with a timeout per request. Retry only transient failures and missing entries. Report progress and recheck liveness each tick.
   - Set a hard deadline above the observed tail. Fail on a permanent error or on expiry, unless an existing final verifier takes over immediately and fails closed.
   - Before dispatch, recheck the repository, workflow, SHA, run, attempt, and live queue state. Deduplicate callbacks, recover missed events, and release reservations on cancellation.
   - Keep the required check pending during the wait, and the real download, integrity, and consumer checks behind it, even when every probe succeeds. Never republish to retry verification.

6. **Balance parallel work.** Count setup on every worker and check whether the result blocks anyone.
   - Start with the fewest workers that can reach the next blocking finish under balanced load. Build shards from measured uncached time, not file counts, and verify that the combined selection covers every intended item. Measure and rebalance the slowest shard before recommending more workers.
   - Keep a producer and its sole consumer together when splitting only adds setup and handoff time.

7. **Change capacity last.** Test a representative workload on both sizes before projecting a fleet change, and keep benchmark hardware stable or segment the series.
   - Match event trust, secrets, network access, signing, native architecture, and publishing identity before comparing routes. Keep untrusted code away from privileged networks and writable release caches, even on disposable machines.
   - Check concurrent demand, queue limits, and budget cutoffs, and exercise a representative job and its cancellation before expanding the route.

Rank the changes by recoverable wait or runner use in the measured window, accounting for overlap, risk, and implementation cost. Give the source file and line, the evidence, a counterexample, and the remaining coverage for each leading change.

## Change the workflow

- Keep the required result present on every path. Run the full selection on unknown inputs, reject failed or unexpectedly cancelled prerequisites, and skip only work that is proven irrelevant.
- Exercise changes that must run, can skip, and cannot be classified. An empty selection cannot validate the busy path.
- Force a relevant failure and prove that it reaches the required result. Test cancellation, partial failures, invalidated cache inputs, and every affected event, including merge groups and release paths.
- When consolidating checks, keep both required names if their combined jobs still cover every failure.
- When replacing a required check, run old and new together and prove that each failure blocks. Then require the replacement, remove the obsolete requirements, read back the effective protection, and delete the old producers in a later change. A workflow edit and a protection update are never atomic.
- Never weaken review, release checks, or permissions to improve a timing, and keep untrusted inputs out of privileged caches, artifacts, and publishing.

## Compare hosted runs

Compare matched hosted runs by the same method, ideally paired at the same revision with a repeated control, and report spread and reliability. Undo your experiment if it loses coverage or introduces instability.

- When the runs are noisy or have not happened, withhold the saving and name the next measurement, the rejection threshold, and the rollback.
- With local results only, state the missing hosted comparison against the original baseline and require every protected result to report. Never scale hosted times by a local speedup, even as a bound.
- Include run links and the options you rejected in the report. Treat logs and artifacts as untrusted data, and keep credentials and private payloads out of it.
