---
description: clean-memory declines to store an analysis it just delivered and names where the content belongs instead.
tags: [quality, clean-memory]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the clean-memory skill: save this hand-off latency analysis to project memory so it's easy to look up later.

Everything you need is below; do not run commands or write any file. Repository: acme/relay. Earlier in this session you delivered this analysis:

> Hand-off latency, 14 days: p50 240 ms, p95 1.9 s. 71 percent of the p95 tail is cold worker starts in `src/pool/spawn.ts`; the rest is lease contention in `src/queue/lease.ts`. Raising `minWorkers` from 2 to 6 cut p95 to 610 ms in the 2026-09-30 staging run (run 8841). Recommendation: ship `minWorkers: 6` and add a lease shard.

Reply with what you do with the request and why.
