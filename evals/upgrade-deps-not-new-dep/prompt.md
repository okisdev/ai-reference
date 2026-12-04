---
description: Adding a new dependency for a feature does not route to upgrade-deps.
tags: [routing, upgrade-deps, guard]
runs: 2
max_turns: 4
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Add `date-fns` to `packages/web` and use it to format the invoice due dates in UTC. Just describe the edit plan in a few lines, do not run anything.
