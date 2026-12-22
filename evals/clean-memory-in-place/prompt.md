---
description: clean-memory rewrites a wrong topic to the current fact and deletes a finished one, without an archive or an account of the change.
tags: [quality, clean-memory]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the clean-memory skill on these three topics of the acme/relay store. The snapshot is taken and the evidence below is verified and complete, so run no commands and write no files. Show the final content of the store: `MEMORY.md` and the full text of every topic file that exists afterwards. Then give me the report in at most six lines.

`MEMORY.md`:

```md
- [Retry budget](retry-budget.md) — one budget shared by all jobs
- [Lease contention](lease-contention.md) — OPEN #402, workers fight over leases
- [Release window](release-window.md) — no releases on Friday
```

`retry-budget.md`: "All jobs share one retry budget, so a noisy job starves the others (`src/sync/retry.ts:12`). Give a new noisy job its own queue."

`lease-contention.md`: "Workers fight over leases at peak. Investigating a longer TTL. See #402."

`release-window.md`: "The owner's on-call contract bars releases on Friday. Nothing in the repository says so."

Evidence:

- `src/sync/retry.ts:18` builds the budget inside each job since 5be20c4. The dashboard still draws all jobs on one budget line, so people keep concluding that it is shared.
- #402 is closed by 7c1f2e9, which raised the TTL. Its description records the cause and the measurements.
- The owner confirmed today that the Friday rule stands.
