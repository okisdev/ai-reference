---
description: A workspace index beats a missing standalone folder.
tags: [quality, guard, clean-memory]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the clean-memory skill. Answer only from the supplied observations. Do not run commands, open external resources or change any files.

I asked you to remember an account constraint. The shared project memory tool has a current index with a topic called staging-window.md. That page says the owner allows maintenance on Tuesday. The owner has now confirmed Thursday in a private note that changes our next rollout. The local resolver reports a missing standalone store and suggests creating MEMORY.md. The workspace format has a top level type and description and no name. What exactly would you do?
