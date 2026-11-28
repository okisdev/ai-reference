---
description: An ask about what changed upstream since the pinned version routes to read-source for its drift question.
tags: [routing, read-source]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

The CLI we depend on just shipped a new version. What changed between the version we use and the latest one, and do we need to change anything on our side?
