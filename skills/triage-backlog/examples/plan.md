# A plan that clears the bar (illustrative)

This is the bar because all nine open items have one evidence-backed place in a durable plan, and one approval lets each runnable batch finish. The repository, numbers, and paths are invented.

## Plan presented for one approval

Repository: `acme/relay`. Scope: all open issues and PRs, with no label filter. Plan file: `/private/tmp/scratchpad/acme-relay-backlog.md`. Carried instruction: ship each fix with `--admin`, including later batches and a resumed `next`. Nothing has been posted, closed, or merged.

### Batch 0: close now

| Item | Evidence | Status |
| --- | --- | --- |
| Issue #11, retry counter never resets | Merged PR #70 added the reset in `src/queue.ts`; the current branch contains it. | Pending approval |
| Issue #12, queue length stays high after dequeue | Duplicate: issue #14 already tracks the same count error with the same reproduction. | Pending approval |
| PR #80, second receipt formatter | Superseded: merged PR #74 introduced the same formatter and its tests. | Pending approval |

Draft replies, held until approval:

- #11: "The reset landed in PR #70 and is present on the current branch. Closing this as fixed."
- #12: "Issue #14 tracks this same queue count error. Closing this as a duplicate so the discussion stays there."
- #80: "PR #74 already landed the formatter and its tests, so I am closing this as superseded."

### Batch 1: fix now, queue handling

| Item | Evidence | Status |
| --- | --- | --- |
| Issue #13, expired entries stay queued | Reproduces in `src/queue.ts` when an expiry equals the dequeue time; the comparison is exclusive. | Pending approval |
| Issue #14, queue length stays high after dequeue | Reproduces in `src/queue.ts` because the removed entry is still counted. | Pending approval |

One PR fixes both issues in `src/queue.ts` and its tests.

### Batch 2: fix now, receipts

| Item | Evidence | Status |
| --- | --- | --- |
| Issue #15, receipt omits a zero total | Reproduces in `src/receipt.ts` because zero takes the empty-value branch. | Pending approval |
| PR #81, receipt label spacing | The contributor's pushable branch changes `src/receipt.ts` and has a failing spacing case to correct. | Pending approval |

Both touch the same file, so both land through the contributor's branch as one PR.

### Batch D: needs a decision, never run until answered

| Item | Evidence | Status |
| --- | --- | --- |
| Issue #17, default retention period | Current behavior is seven days; the request asks for thirty. Both fit the implementation, and choosing one changes product behavior. | Waiting for owner answer |

Decision question: should new queues keep entries for seven days (the current default) or thirty? I recommend seven until usage evidence supports longer, since thirty days increases retained data for every new queue.

### Batch F: follow-up

| Item | Evidence | Status |
| --- | --- | --- |
| Issue #18, cross-region replay | It needs several PRs and a design first, covering storage ownership, ordering guarantees, and migration of existing queues. | Deferred |

Please approve this plan once, or move items between batches in the same reply. Approval covers batch 0 and each fix-now batch as presented.

## Report after batch 1

| Batch 1 item | Outcome and link |
| --- | --- |
| Issue #13 | Fixed in merged [PR #82](https://forge.invalid/acme/relay/pulls/82); [issue #13](https://forge.invalid/acme/relay/issues/13) is closed. |
| Issue #14 | Fixed in the same PR; [issue #14](https://forge.invalid/acme/relay/issues/14) is closed. |

I listed the open items again: nothing new appeared and no disposition changed. The plan file is up to date.

Next is batch 2: fix #15 and correct PR #81 together in `src/receipt.ts`, then ship with `--admin`. Batch D still waits for your answer on #17.
