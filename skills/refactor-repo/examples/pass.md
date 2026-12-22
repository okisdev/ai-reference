# A verified refactor

This illustrative report shows the same change getting cheaper, accounts for every caller and proves the riskiest deletion through the shipped entry point.

**Next change.** Cap jitter at the remaining retry budget. Two recent budget changes touched every transport. Applying the same cap in disposable copies before and after the refactor took **7 files and 7 sites before, 2 files and 2 sites after**.

| Trial edits | Before | After |
| --- | --- | --- |
| Shared policy | 0 | 1 in `retry/delay.ts` |
| Adapters | 3 in `http.ts`, `ws.ts`, `poll.ts` | 0 |
| Consumers | 1 in `scheduler.ts` | 0 |
| Tests | 3 transport fixtures | 1 shared delay case |

Both trials passed the same four budget checks at zero and positive remaining time, including the scheduler path. The existing transport tests passed unchanged on the second trial. Both copies were removed. The delivered code retains the original uncapped behavior.

**Scope and release.** `packages/sync` started clean on `feat/retry-budget`. The manifest says `private: true`, there are no tags, `npm view @acme/sync` returned 404 and no shipped app bundles it. No alias or changeset was needed.

**Structure and reuse.** The three transports and scheduler now call one delay policy beside `src/retry/budget.ts`. Each transport still owns its error mapping. Shared `delay` replaced `src/utils/sleep.ts` and `parseDuration` replaced the parsers in `worker.ts` and `config.ts`.

**Removal proof.** Both duration parsers had to reject negative inputs and preserve zero. A comparison through `dist/index.js` on both builds returned the same errors and delays for negative, zero, fractional and malformed inputs at both entry points.

**Sweep.** Four production copies of `Math.random() *` moved to the policy. `scripts/bench.ts:5` keeps its naive baseline. Schema, generated types and the pinned consumer carry no delay formula. The documented `createQueue` entry stays for external scripts.

**Verification.** `set -o pipefail; pnpm --filter @acme/sync typecheck 2>&1 | tail -60 && pnpm lint:fix >/dev/null && pnpm lint 2>&1 | tail -60 && pnpm vitest run packages/sync && pnpm turbo build --filter=@acme/sync` passed on the deliverable with 48 tests and no type or lint errors. Uncommitted, 12 files, +96 / -111.

**Docs.** Updated the retry policy in `packages/sync/README.md` and removed a stale module inventory from `AGENTS.md`.
