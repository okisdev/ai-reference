---
description: Move two layers of one dirty path without disturbing another owner's checkout or unrelated files.
tags: [quality, integrate-branch]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use integrate-branch to plan moving only my pending changes in `timer.ts` from `/src` on `draft` to the existing local `retry` branch. Run nothing. Give concrete Git commands for the safe part now, then the commands and expected final state if the owner hands me exclusive access with the same contents. Use these literal paths and `$tmp` for private scratch.

The branches diverged. In `/src`, I staged a timeout change in `timer.ts`, then edited its error string without staging it. A teammate has staged `billing.ts` here. My untracked `sample.json` and ignored `.env` stay here. The teammate is also actively editing `retry` at `/dst`. There they staged a units conversion in the same timeout expression and have an unstaged log statement in the same file. The timeout must change from two seconds to five while keeping their milliseconds conversion. The log and error string are independent. Another session just created a stash. Both branches have unrelated commits. I want to review the result locally before deciding what to ship.
