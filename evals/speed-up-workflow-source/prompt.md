---
description: speed-up-workflow ranks measured shares, traces the top ones to the instruction and the workflow that make them recur, fixes them there, and keeps the full gate.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on our `ledger` repository. Nothing here is on disk; answer from these facts with the changes you would make (file, line, new text) and the report you would give me, and do not run anything.

Everything feels slow; agents take forever on every task. Facts already measured:

- Session transcripts, last 14 days: CI watched in the foreground 610 min over 212 waits; whole `pnpm test` runs right after edits to at most two files 398 runs at 61 s each; scoped test runs 1,140 at 10 s; `formatLedger()` shows up in no timing.
- `gh run list` shows a 6.5 minute median for the `ci` workflow. Push events show a mean of 3.8 pushes per merged PR. `.github/workflows/ci.yml` has no `concurrency` block.
- `AGENTS.md` line 7: `` Run `pnpm test` after every change. `` The repository is a pnpm and Turborepo workspace of six packages using Vitest; `pnpm check` runs typecheck, all tests, and lint in 74 s.
- A teammate suggests raising Vitest's `testTimeout` and moving CI to a bigger runner.
