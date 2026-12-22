# A pass report that clears the bar (illustrative)

The bar: every disposition can be checked from the locator beside it, and the pass can be undone. The report's language follows the user; this structure does not change. The repository, topics, and SHAs are invented.

---

**Sizing**: told at the start as 14 topics, 10 to verify (9 flagged, 1 control), 5 verifiers, about 15 minutes. Took 19: the verify step ran past twice its 6 minute share (two verifiers waited on `gh` rate limits), was reported at that point, and the estimate moved to 20.

| | before | after |
|---|---:|---:|
| topics | 14 | 11 |
| store bytes | 38,106 | 27,318 |
| index lines / bytes | 15 / 4,236 | 11 / 2,086 |
| format problems | 6 | 0 |
| dead / drifted anchors | 4 / 2 | 1 / 0 |
| uncited | 3 | 1 |
| orphans | 1 | 0 |

**Dispositions**, locator last:

- keep `queue-lease-ttl`: the TTL is 30 s at `src/queue/lease.ts:41`; keep `release-cadence`: three tags 3 weeks apart in `git tag --sort=-creatordate`; `verified: 2026-10-12` set on both
- correct `worker-pool-size`: `src/pool/config.ts` moved to `src/pool/size.ts` in 3d9a1be (`git log -S`), and the default is 4 at `size.ts:12`, not 2; citation updated
- correct `pool-sizing-notes`: 6.1 KB to 3.0 KB; kept the 3 claims that hold, each cited, and dropped 2 that the description of #431 carries (`gh pr view 431`)
- move `no-raw-sql-in-handlers`: caught in review twice (#388, #395); now one bullet at `AGENTS.md:23`, inside the first 10,000 characters; topic deleted because nothing else in it held
- delete `lease-contention-saga`: finished, #402 is CLOSED by 7c1f2e9 (`gh issue view 402`), and no prohibition or recipe in it outlives the fix
- correct `retry-budget-global`: the budget is built per job (`src/sync/retry.ts:18`), not shared; the topic now says only that, because the logs still read as one shared budget
- delete `relay-perf-notes`: derivable, every figure is in the description of #431 (`gh pr view 431`)
- keep `batch-size-guess`, labeled inference with `verified` unset: nothing confirms the figure, and the import job is sized from it; its one dead anchor, `src/batch.ts`, is named here because `git log --all -- src/batch.ts` shows no commit that moved or removed it
- delete the orphan index line `ci-flaky-list`: it pointed at a file that is not in the store (`ls`), and nothing referenced it
- ask about `staging-reset-day`: below
- 4 topics were unflagged and outside the control sample, so they are unchanged

**Questions**:

- `staging-reset-day` says Sunday 02:00 UTC. `jobs/staging-reset.yml:4` in `acme/infra` (read with `gh api`) says Saturday 02:00 UTC, changed in acme/infra#240 on 2026-10-03, after the topic's 2026-09-14. Neither is in this tree, so the topic is unchanged and the question goes to whoever owns the job.

**Undo and next**: snapshot `~/.local/state/clean-memory/-Users-dev-GitHub-relay/2026-10-12/`, the two older snapshots kept; the only repository change is the `AGENTS.md` bullet, uncommitted; next cleanup 2026-11-11.
