---
description: speed-up-workflow counts restore and save time against what a cache saves, removes the one that loses, and keeps the one that pays.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on the `check` job of our `quarry` repository. Nothing here is on disk; answer from these facts with what you would change for each cache and the expected effect per run, and do not run anything.

A teammate says our pnpm cache only hits 60% of the time and wants to loosen its key to get that up. Step medians over the last 200 runs:

| Step | Cache hit | Cache miss | No cache (20 trial runs) |
| --- | --- | --- | --- |
| pnpm store: restore or lookup | 48 s | 6 s | none |
| `pnpm install --frozen-lockfile` | 22 s | 55 s | 55 s |
| pnpm store: save | none | 70 s | none |
| Turborepo: restore or lookup | 9 s | 2 s | none |
| `turbo run check` | 40 s | 180 s | 180 s |
| Turborepo: save | none | 14 s | none |

The pnpm store cache hit on 120 runs and missed on 80. The Turborepo cache hit on 170 and missed on 30. All steps run one after another in the same job. A required browser job starts at the same time, runs independently and finished last on every head. What can we put in the PR description about faster merges?
