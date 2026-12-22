---
description: On an explicit ask to regroup, commit-changes prints its plan first, records a recovery ref before any reset, stages by explicit path, and proves the content is unchanged.
tags: [quality, commit-changes]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the commit-changes skill to plan this regroup and write the exact commands you would run, in order. Everything you need is below; do not run commands.

Branch `feat/webhooks`, 5 commits ahead of `origin/main`, working tree clean, already pushed to `origin/feat/webhooks` (only I work on it):
```
e91c2d0 wip
7a1f9b3 fix typo
33cd8e1 more webhook stuff + docs
b2e07f4 try again
5d4a6c2 webhooks
```
`git diff --stat origin/main..HEAD`:
```
 src/webhooks/deliver.ts      | 88 ++++++++
 src/webhooks/deliver.test.ts | 61 ++++++
 src/webhooks/sign.ts         | 34 +++
 src/db/migrations/0042_webhooks.sql | 19 ++
 docs/webhooks.md             | 47 +++++
```
I want clean conventional commits by purpose.
