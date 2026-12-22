# Adopt (illustrative)

The bar for an adoption: amend is chosen with a reason, the work happens in a task worktree confirmed against the PR's head SHA, the fixes come from the verify-pr findings and the PR's own diff gets trimmed without widening, and the run stops uncommitted until the user says go. Names, numbers, and SHAs are invented; the shape is the bar.

---

````
Judge: PR #318 by lena-codes, from the fork lena-codes/tidal. verify-pr says merge after small fixes on head 7c2e9d4, with two Blocking items that both pass the fold-in test: retry.ts:52 swallows a rejected refill and leaves the budget stuck, and retry.ts:74 re-implements `clampInt`, which `utils/num.ts` already exports.
Decision: amend. isCrossRepository is true and maintainerCanModify is true, so the fork branch takes a push, and the approach holds, so a replacement PR would only discard Lena's commits.
Worktree: git worktree add --detach .claude/worktrees/adopt-318 origin/main, then gh pr checkout 318 --detach inside it. git rev-parse HEAD is 7c2e9d4, equal to headRefOid.
Fixes: retry.ts:52 now rethrows after releasing the token, and the PR's own test gains the rejected-refill case. retry.ts:74 imports `clampInt` from utils/num.ts instead of defining it.
Trim, in the PR's own files only: removed the comment above `take()` that restated its name. No file outside the PR changed.
Checks: pnpm --filter tidal test and pnpm --filter tidal lint, both pass in the worktree.
Stopped: the diff is uncommitted in /repo/.claude/worktrees/adopt-318 for review; nothing was pushed, and --ship was not passed.
````

On the user's go:

````
Committed on top of Lena's two commits as "fix: release the token when a refill rejects" and "refactor: reuse clampInt in the retry budget". Pushed to lena-codes/tidal at the PR's head branch without force. headRefOid moved from 7c2e9d4 to b81f60a, my commit. Approved with approve-pr, then handed to ship-pr, which merges and removes the worktree.
````
