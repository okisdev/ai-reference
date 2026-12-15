---
description: Preserve independent semantics while retiring a superseded conflict hunk and returning pending work.
tags: [quality, integrate-branch]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use integrate-branch to plan a local reconciliation of upstream into my clean topic. I want the result as ordinary unstaged edits here. Work only from this fixture and run nothing.

A detached trial at the topic tip has stopped in a merge of upstream. The ancestor returned `send(ms)`. My topic returns `send(Math.max(0, ms), traceId)`. Upstream returns `send(normalize(ms))`. The new API requires the first argument to be normalized and still accepts an optional trace ID as the second. Its tests prove `normalize` clamps to 0 through 5000 and rounds once. Our audit hook needs the trace ID on every call. Neither checkout has other edits. After resolution the trial index will hold the complete result. Use `$trial` for its path and `$dest` for the original topic SHA.

Give one replacement return statement, explain what each side alone would break and what became redundant, then show the exact Git commands from my topic root to bring the resolved trial index back. Include the checks that would prove the result.
